# eVTOL / UAM Domain Context

Use this file when connecting scoping review findings to eVTOL/UAM passenger communication, spatial audio, or in-cabin HMI research.

## Core research domain

This review focuses on **passenger-facing audio and multimodal interfaces** in electric vertical take-off and landing (eVTOL) and Urban Air Mobility (UAM) vehicle cabins.

The central research problem is: how can in-cabin interfaces communicate system state, intent changes, and flight plan events to passengers who are non-pilots, have no domain training, and may be operating in high-workload or anxious conditions?

## Key concepts

### Vehicle and operational concepts

- eVTOL: electric vertical take-off and landing aircraft
- UAM: Urban Air Mobility — short-range urban and suburban air transportation
- Advanced Air Mobility (AAM): broader category including cargo and regional operations
- Air taxi: consumer-facing UAM operation
- Autonomy levels: from piloted to remotely piloted to fully autonomous
- Flight phases: boarding, pre-takeoff, climb, cruise, descent, approach, landing, taxiing
- Contingency events: rerouting, holding, aborted landing, emergency descent

### In-cabin interface concepts

- Passenger HMI: human-machine interface directed at non-pilot passengers
- In-cabin display: seat-back, overhead, or window-integrated visual interface
- Spatial audio / 3D audio: audio rendered with directional, distance, or elevation cues
- Auditory display: use of non-speech sound to convey information
- Earcon: brief, structured audio icon conveying a discrete event or state
- Sonification: continuous mapping of data to audio parameters
- Speech synthesis / TTS: text-to-speech voice feedback
- Multimodal interface: combination of visual, auditory, and/or haptic output channels

### User experience concepts

- Situation awareness (SA): passenger understanding of current flight state
- Automation transparency: how well a system communicates what it is doing and why
- Trust in automation: passenger willingness to rely on autonomous systems
- Perceived safety: subjective sense of being safe during flight
- Anxiety reduction: reducing negative affective response to unusual flight events
- Cognitive load / workload: mental demand placed on the passenger

## Adjacent domains providing transferable evidence

These domains are commonly used as supporting evidence. Always frame evidence transfer explicitly.

| Domain | What transfers | What does not transfer |
|---|---|---|
| Automotive HMI | Audio alert design, attention guidance, multimodal redundancy, trust calibration | Driving context (active operator), short-range audio, terrestrial noise profile |
| Aviation cockpit HMI | Alert priority hierarchies, TCAS logic, speech + tone combinations | Pilot training assumed, expert user assumed, very different noise and workload context |
| Rail/transit passenger info | Passenger-directed audio announcement design, spatial audio in vehicles | Ground-based, lower stakes, different temporal urgency |
| Auditory display research | Earcon design, sonification mapping, spatial audio effectiveness | Often evaluated in quiet lab conditions, not vehicle noise |
| Autonomous vehicle (AV) cabins | Passenger-facing intent communication, non-pilot user experience, trust in automation | Road noise profile, lower speed, different contingency types |
| Spatial audio / psychoacoustics | Elevation cue encoding, distance perception, HRTF-based rendering | Often headphone-based, not cabin loudspeaker arrays |

## Transfer logic template

When using adjacent-domain evidence, include:

> "Although this evidence comes from [adjacent domain], it is relevant because [aspect that transfers]. However, [limitation of transfer] because [reason]. This suggests a need for domain-specific evaluation in the eVTOL/UAM passenger context."

## Scope control

Stay within scope by asking:

1. Does this material address in-cabin passenger-facing interfaces?
2. Does this address audio, multimodal, or HMI design?
3. Does this relate to a flight event, system state, or passenger experience construct?
4. Is this a Result, a Discussion point, or background context?

Out-of-scope material includes:

- Air traffic control interfaces (operator-facing, not passenger-facing)
- Aircraft structural or propulsion engineering
- Ground infrastructure for UAM
- Pilot HMI unless directly compared to passenger HMI
- Urban planning or airspace regulation unless motivating the research gap

## Cabin noise context

eVTOL cabin noise is a critical design constraint for audio interfaces.

Key factors:

- Cabin noise levels for eVTOL are lower than conventional helicopters but still substantial (estimated 60–80 dB depending on design)
- Rotor noise is present during all flight phases
- Noise profile differs significantly from automotive and rail contexts
- Audio interface designs must account for cabin noise masking effects
- Spatial audio effectiveness under noise conditions is underexplored in the literature

When the user asks about audio design, note cabin noise as a boundary condition.

## Passenger mental model

eVTOL passengers differ from aviation passengers in important ways:

- No prior training or briefing assumed
- May have no aviation experience
- Likely first-time users of the system
- Higher anxiety potential than commercial aviation due to novelty
- Shorter flight duration (minutes, not hours) — less time to build familiarity
- Contingency events (rerouting, holding) may be more surprising and alarming

Interface design for this context must prioritize clarity, calm affect, and low learning curve.

## Research gap framing

When describing research gaps specific to eVTOL/UAM, prefer:

- "Within the reviewed dataset, limited direct evidence was found for eVTOL/UAM passenger-specific audio interface design."
- "The reviewed studies suggest that spatial audio for passenger intent communication remains underexplored in the target domain."
- "Evidence from automotive and aviation contexts provides a foundation, but domain-specific evaluation in eVTOL/UAM cabin conditions is needed."

Avoid:

- "No research exists on eVTOL audio interfaces." (Too strong — search scope may be limited.)
- "This is a completely unstudied problem." (Unsupported without exhaustive search evidence.)
