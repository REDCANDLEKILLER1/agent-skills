---
name: multiplayer-game-server
description: "Design, build, host and load-test a real-time multiplayer game server for a shared-world presence game: authoritative rooms with schema-based delta state sync (Colyseus), room-per-area channels with population caps, interest management via per-client state views, server-authoritative rules (clients send intent, never results; hidden data is never serialized to a client who must not see it), autosave/spawn persistence on small durable storage, invite-token auth, and a bot load test that proves capacity before real players are invited. Includes the capacity-math method (per-player bandwidth, per-room encoding cost, the co-location failure mode) and small-box ops (one modest dedicated server, hard memory budget, TLS-terminating proxy, service supervision). Use when adding multiplayer to an existing single-player web/Three.js game, choosing between a framework and raw WebSockets, sizing a server for hundreds of concurrent players, or writing the load test that turns capacity estimates into measurements."
license: MIT
compatibility: Any agent with file access and a shell. Examples use Colyseus (Node.js/TypeScript) because it is the framework this method was distilled on; the architecture, capacity method and load-test discipline transfer to any room-based authoritative framework.
allowed-tools: Read, Bash
metadata:
  version: "1.0"
  skill-author: Written by Remy for Michael Nappier, distilled from a production design study (see Attribution)
  last-reviewed: "2027-01-01"
  source: Colyseus documentation (MIT framework, docs read 2027-01-01) · Gabriel Gambetta, Fast-Paced Multiplayer I–IV · Glenn Fiedler, Gaffer On Games · Valve, Source Multiplayer Networking
---

# Multiplayer Game Server — authoritative rooms, honest capacity

How a single-player web game becomes a shared world that hundreds of
people can stand in together, on one modest server, without the
capacity numbers being fiction. The pipeline has five stages: pick the
model, shape the rooms, write the state contract, do the capacity
math, and prove it with bots before inviting humans.

**Boundary, standing rule:** the server is the authority and the
record. Clients are untrusted input devices with screens. Anything a
player must not know is never sent to their client — filtered at
serialization, not hidden at render. Capacity is a measurement, not a
vibe: estimates are written down so the load test can replace them.

## Stage 1 — Pick the model before the framework

Three networking models exist (Fiedler's taxonomy); know why two are
wrong for a shared world:

- **Deterministic lockstep** (peer-to-peer, inputs only): needs
  bit-exact simulation on every machine and waits for the slowest
  player. Right for RTS replays, wrong for a walk-in world with
  late joiners.
- **Client/server, authoritative** — the correct default. Clients send
  **inputs/intent**; the server owns all state and sends results back.
  Gambetta's founding rule: *don't trust the player* — a client that
  claims "I'm at (20,10)" gets ignored; a client that says "I want to
  move right" gets validated.
- **Client-side prediction + reconciliation** is a *layer on top of*
  the authoritative model, not an alternative: predict your own
  movement locally, reconcile when the server's answer arrives. Add
  it only when measured input lag demands it — at walking pace with
  a 10 Hz authoritative echo, plain interpolation (Stage 3) usually
  suffices, and every layer you skip is a bug class you don't own.

**Framework vs. raw WebSockets.** Raw `ws` gives total control and
makes you the author of: room lifecycle, state diffing and binary
encoding, per-client visibility filtering, seat reservation,
reconnection windows, and a load-test harness. Those are precisely
the components that fail subtly (stale state, patch storms, desync).
A room framework — this method uses **Colyseus** (Node/TypeScript,
MIT) — provides all of them: schema-defined state with automatic
binary **delta patches** at a configurable `patchRate`, per-client
`StateView` filtering, `allowReconnection()` seat-holding, Redis
presence/driver for multi-process scaling, and an official load-test
tool. The honest costs: WebSocket/TCP transport (head-of-line
blocking under loss — acceptable for presence, wrong for a twitch
shooter), a per-view encoding cost that grows with view count, and a
framework dependency. Reach for raw sockets only when you can name
the specific framework behavior you must outrun.

## Stage 2 — Rooms are areas; caps are architecture

One room *type* per distinct space in the world (a deck, a hall, an
arena, a private suite). A player is in exactly one room at a time;
a door or lift ride is a leave + join. Rules:

- **Every room has a population cap**, set from the *client's*
  rendering budget and the room's encoding cost, not from optimism.
  A full room spawns a parallel **overflow instance** of the same
  area instead of growing. Instancing is a day-one design element,
  not a scaling retrofit.
- **Solo/scripted sequences stay un-networked.** Onboarding rides,
  cutscene transits and tutorials run instanced per player. Network
  the persistent world; don't network the film.
- **Arrival is the save event.** Design one unambiguous world-entry
  moment (crossing into the persistent world) and hang the autosave
  on it: avatar, progress, place. Returning players **spawn at their
  saved place** — the "return/wake" path is the spawn system, not a
  side feature. No save menus, no "did it keep my progress?"
- Rooms belong to one process each. Scale by adding processes
  (framework presence/driver over Redis) before adding machines.

## Stage 3 — The state contract

Define synced state once, as typed schema, shared by server and
client. Discipline:

- **Smallest types that fit.** A walking player is position
  (3 × float32), yaw (float32), an animation-state byte, and a phase
  offset — roughly 25–35 bytes per patch when moving, ~0 when still
  (deltas send only changes). Every byte multiplies by players ×
  patch rate.
- **Reference bulky, rarely-changing data; never stream it.** Avatar
  trait sets, inventories, profiles: send on join and on change
  events, referenced by key in the hot state. The 10 Hz patch carries
  motion, not wardrobes.
- **Rates:** simulate server-side at ~20 Hz; patch state at
  **10 Hz** for presence (framework default is often 20 Hz — halve it
  unless the game is a shooter; Valve's Source *shooter* ships
  20 snapshots/s). Remote entities are **rendered ~100 ms in the
  past**, interpolated between the last two patches — Source's
  `cl_interp` default is the reference number. Smoothness comes from
  the interpolation buffer, not from update frequency.
- **Interest management:** each client's view contains themselves +
  the **~40 nearest** others at full detail. Beyond that: a low-rate
  tier (position only, ~2 Hz) or exclusion, per area. Implement with
  the framework's per-client view (Colyseus `StateView`: fields
  tagged `.view()` serialize only to clients holding that instance).
  Each distinct view costs an extra encoding pass — keep views few
  and small. If a room ever needs graded detail under a hard
  bandwidth budget, Fiedler's **priority accumulator** is the
  reference algorithm: every object accrues priority each tick, you
  send the highest-priority updates that fit the budget, unsent
  objects keep their accumulated priority so nothing starves.
- **Jitter is real:** patches arrive clumped (2, 0, 1, 2…). The
  interpolation buffer *is* the jitter buffer — never render on
  arrival.

## Stage 4 — Authority, persistence, auth

- **Server-authoritative, structurally.** The server is the only
  writer of state. It validates every intent (speed caps, area
  bounds, interaction distance) before applying it. Hidden data is
  enforced at serialization: a view-filtered field is *absent* from
  that client's patches — a modified client cannot display what it
  never received. Persistence writes are computed server-side from
  server state, never accepted as client-supplied save blobs (a
  client-side save cache is fine; it is not the record).
- **Persistence sized to the truth.** A presence game's records are
  kilobytes per player and writes are rare (entry autosave, area
  transitions, heartbeat). Start with **SQLite in WAL mode** behind a
  small repository interface: zero extra daemon, zero extra RAM,
  trivial backups. Graduate to Postgres when multiple server
  processes must write concurrently at volume or a funded at-scale
  phase arrives — the repository seam makes it a module swap.
- **Invite auth for test phases.** Per-person signed tokens (HMAC or
  JWT), validated in the room's auth hook before any state exists.
  One token = one named identity; display names come from the token
  record, not client input; tokens individually revocable; no public
  registration endpoint until launch is a decision someone makes on
  purpose.

## Stage 5 — Capacity math, then bots

Do the arithmetic *before* the load test, so the test has something
to falsify.

**Per-player bandwidth.** Downstream per client ≈ (visible moving
players) × (bytes per player-patch) × (patch rate). Worked example
at this skill's defaults: 40 visible × ~30 B × 10 Hz ≈ 12 KB/s
(~96 kbit/s) worst case per client; a typical mixed crowd (a dozen
nearby, half idle) runs 2–4 KB/s. Server egress = Σ over clients;
300 concurrent at ~5 KB/s average ≈ 12 Mbit/s — noise on a
500 Mbit/s uplink. **Bandwidth is almost never the wall at
hundreds-of-players scale.** Framework baseline for calibration
(Colyseus FAQ): ~2–5 KB RAM per connection; a 1 vCPU / 1 GB server
typically carries 1,000–2,000 concurrent connections for simple
games.

**The real costs, in order:**
1. **RAM contention with the box's other tenants** — the game server
   gets a hard budget (1–2 GB) enforced by the supervisor, monitored
   with an alarm. Swap is a cushion, never a plan: a swapped game
   server is a stuttering world.
2. **Patch encoding CPU** — a room's patch is encoded once and the
   same bytes go to every client, *except* each distinct per-client
   view adds an encoding pass. Cost grows with views × room size;
   small views are the control.
3. **The co-location failure mode** — N players in one room, all in
   everyone's view: per-client downstream grows linearly in N,
   encoding ~quadratically, and client devices must animate N
   avatars. *This* is the design that breaks, and Stage 2's caps +
   Stage 3's view limits exist to make it unreachable.

**Load test (the proof).** Use the framework's bot tool (Colyseus:
`@colyseus/loadtest`) with bots that behave like players: join with
real tokens, distribute across areas in realistic proportions, walk
waypoint loops, change areas, idle, drop and reconnect. Know the
harness's own limits or you'll measure the wrong machine: all bots
in one load-test process share one core and each *decodes* every
patch it receives (docs' example: 500 clients × 20 patches/s =
10,000 decodes/s on one core; ~200 clients per process is the usual
guidance) — so run multiple harness processes, **from a different
machine than the server**, with the server's normal co-tenants live.

**Pass bar, written before the run** (adapt numbers to your world):
300 concurrent bots for 30 sustained minutes; zero failed joins;
p95 patch latency < 150 ms; server RAM inside budget with no swap
growth; event-loop lag p99 < 50 ms; a reconnect-storm test (mass
simultaneous drop) recovering cleanly. Any failed line stops the
phase. Afterwards, **replace the estimates in the design doc with
the measured numbers** — a report that keeps its estimates after
measurement is fiction.

## Small-box ops

- One modest dedicated server is a legitimate home for a tester-phase
  world. Supervise the game server as a system service with a hard
  memory cap: if it exceeds budget it restarts loudly instead of
  eating a neighbor's RAM quietly.
- Terminate TLS at the box's reverse proxy (Caddy/nginx) and proxy
  `wss://` to the localhost game port; browsers require secure
  sockets from HTTPS pages. Serve the static game from the same box
  so page, assets and socket deploy as one unit.
- Raise the OS file-descriptor limit for the service user *before*
  capacity work (default ~1024 silently caps connections and will
  impersonate a game bug).
- Drain on deploy: the framework can notify and empty rooms on
  shutdown signals — never drop players mid-walk for a routine
  deploy.
- Back up the save database off-box on a schedule. The world is one
  disk failure tall until someone funds otherwise; say so in the
  design doc, don't discover it in the incident.

## Done test

A multiplayer job done with this skill is done when:

- The design doc states the **model** (authoritative; prediction only
  if measured lag demanded it), the **room map with caps**, and the
  **state schema** — and the schema is versioned and shared by both
  builders.
- Hidden data is enforced at **serialization** (view filtering), with
  a test or inspection showing a client never receives it.
- The **capacity math is written down** — per-player bandwidth,
  encoding cost, RAM budget, and the named failure mode with its
  structural prevention.
- A **bot load test met a pre-written pass bar**, run from a separate
  machine against the server *with its normal co-tenants live*, and
  the measured numbers replaced the estimates in the doc.
- Returning players **spawn at their saved place**; the entry
  autosave was exercised end-to-end (arrive → save → leave → return
  → wake in place) with a witness client watching.
- The service runs under supervision with a **hard memory cap**, TLS
  terminated at the proxy, fd limits raised, and the save database
  backed up off-box.

## Attribution

Method distilled in our own words from primary sources read
2027-01-01; no code or passages copied.

- **Colyseus documentation** — https://docs.colyseus.io — state
  synchronization and schema discipline, StateView per-client
  visibility, scalability (rooms/processes, Redis presence/driver),
  the FAQ's CCU and per-connection figures, and the load-testing
  guide's harness limits. Framework is MIT-licensed.
- **Gabriel Gambetta**, *Fast-Paced Multiplayer* Parts I–IV —
  https://gabrielgambetta.com/client-server-game-architecture.html —
  the authoritative-server rule (clients send inputs, not positions),
  client-side prediction and server reconciliation, entity
  interpolation, lag compensation.
- **Glenn Fiedler (Gaffer On Games)**, *Networking for Game
  Programmers* — https://gafferongames.com/post/state_synchronization/
  and *What Every Programmer Needs to Know About Game Networking* —
  the three networking models, the priority accumulator, jitter
  buffers, quantize-both-sides, visual smoothing.
- **Valve**, *Source Multiplayer Networking* (Valve Developer
  Community) — tick/snapshot rates, the 100 ms interpolation default,
  one-second position history and the lag-compensation rewind. (The
  Valve wiki refused our fetcher; figures cross-checked against two
  independent write-ups quoting the document.)
- The room-per-area shape, entry-autosave/spawn design, and
  small-box budget discipline come from the owner's own production
  design study for a shared-world web game (private report, January
  2027); only the transferable method is published here.
