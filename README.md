# TRENDING_TOPICS_AGENTS

Practical, self-contained Python agents that assess signal levels on today's
hot real-world topics — AI policy, climate, geopolitics, health, energy, and
tech. Unlike a typical "audit" agent that flags code issues, each agent here
takes a small set of real-world metrics and returns a structured read on how
hot/urgent that topic's signal currently is.

Every agent exposes a single `assess(metrics: dict) -> dict` function and
ships with its own tests.

## Agents

| Agent | Topic |
| --- | --- |

| [AIRegulationComplianceTracker](./AIRegulationComplianceTracker) | AI policy & regulation |
| [DeepfakeElectionRiskAssessor](./DeepfakeElectionRiskAssessor) | Elections & misinformation |
| [ChipExportControlImpactAssessor](./ChipExportControlImpactAssessor) | Semiconductor geopolitics |
| [ExtremeWeatherDisruptionAssessor](./ExtremeWeatherDisruptionAssessor) | Climate & extreme weather |
| [RansomwareThreatLevelAssessor](./RansomwareThreatLevelAssessor) | Cybersecurity |
| [HumanoidRobotAdoptionTracker](./HumanoidRobotAdoptionTracker) | Robotics |
| [AIJobDisplacementRiskAssessor](./AIJobDisplacementRiskAssessor) | Labor & automation |
| [QuantumComputingBreakthroughTracker](./QuantumComputingBreakthroughTracker) | Quantum computing |
| [GLP1SupplyShortageAssessor](./GLP1SupplyShortageAssessor) | Health & pharma supply |
| [EVBatterySupplyChainAssessor](./EVBatterySupplyChainAssessor) | EV & critical minerals |
| [GridResilienceRiskAssessor](./GridResilienceRiskAssessor) | Energy grid |
| [DataCenterEnergyDemandAssessor](./DataCenterEnergyDemandAssessor) | AI infrastructure & energy |
| [SpaceDebrisCollisionRiskAssessor](./SpaceDebrisCollisionRiskAssessor) | Space & satellites |
| [CBDCAdoptionTracker](./CBDCAdoptionTracker) | Finance & digital currency |
| [AvianFluSpilloverRiskAssessor](./AvianFluSpilloverRiskAssessor) | Public health |
| [TariffDeglobalizationImpactAssessor](./TariffDeglobalizationImpactAssessor) | Trade & geopolitics |
| [SocialMediaAgeVerificationComplianceTracker](./SocialMediaAgeVerificationComplianceTracker) | Platform regulation |
| [CarbonCaptureScaleTracker](./CarbonCaptureScaleTracker) | Climate tech |
| [AIContentSlopDetectionAssessor](./AIContentSlopDetectionAssessor) | Web & AI content |
## Getting started

```bash
cd <AgentName>
python -m unittest discover -s tests
```

Each agent folder contains:
- `agent.py` — the `assess()` function
- `README.md` — what it does and how to use it
- `tests/test_agent.py` — unit tests
