# Spark Dynamics MCP Server

Deterministic visual vocabulary for spark, ember, and particle combustion dynamics based on established pyrotechnic classification, steel wool photography techniques, and industrial metalworking spark patterns.

## Architecture

**3-Layer Cost Optimization:**
- **Layer 1:** Deterministic taxonomy (0 tokens)
- **Layer 2:** Parameter mapping (0 tokens)
- **Layer 3:** Prompt enhancement (0 tokens)

**Total Cost:** 0 tokens per enhancement (60-85% savings vs pure LLM)

## Domain Scope

Pure spark dynamics visual vocabulary:
- Spark source classification (pyrotechnic, industrial, natural)
- Flow pattern morphology (willow, brocade, cascade, etc.)
- Particle behavior physics (ballistic, turbulent, laminar)
- Temporal phase structure (ignition → burn → decay → extinction)
- Physical parameters (temperature, velocity, persistence)

**Not Included:** Subject transformation, compositional framing, environmental context (handled by composition with other domains)

## Taxonomy Coverage

### Spark Sources
- **Pyrotechnic:** fountain, sparkler, steel wool (0000/medium), firework shells, roman candles, mines, gerbs
- **Industrial:** angle grinder, welding (SMAW/MIG/TIG), metal cutting
- **Natural/Chemical:** campfire embers, lighter flint, thermite

### Flow Patterns
- **Pyrotechnic:** willow droop, brocade lace, comet trail, palm tree, chrysanthemum, peony, crossette, cascade, kamuro
- **Steel Wool:** circular overhead, horizontal disc, figure-eight, pendulum, spiral helix
- **Industrial:** radial burst, directional spray, arc spatter

### Physical Parameters
- **Temperature Range:** 973K (steel wool) to 3073K (welding)
- **Velocity Range:** 0.5 m/s (embers) to 25 m/s (firework shells)
- **Persistence:** 0.1 seconds (flint) to 60 seconds (sparkler)
- **Travel Distance:** 0.1 meters to 60 meters

## Tools

### Layer 2: Deterministic Mapping

**classify_spark_source(description, prefer_category)**
- Analyzes description and maps to spark source taxonomy
- Returns complete physical properties
- Cost: 0 tokens

**map_flow_pattern(description, source_type)**
- Maps description to established flow pattern taxonomy
- Returns geometry, trajectory, and distribution
- Cost: 0 tokens

**extract_physical_parameters(source, flow_pattern, intensity)**
- Combines source + pattern for complete specification
- Returns all measurable parameters
- Cost: 0 tokens

**analyze_temporal_phase(source, capture_moment)**
- Returns phase timing breakdown (ignition → extinction)
- Includes recommended exposure settings
- Cost: 0 tokens

### Layer 3: Prompt Enhancement

**enhance_spark_dynamics(base_prompt, source, flow_pattern, intensity, emphasis)**
- Applies spark dynamics vocabulary to prompt
- Emphasis options: "geometric", "spectral", "temporal", "balanced"
- Returns geometrically-specified prompt
- Cost: 0 tokens

### Domain Information

**get_spark_dynamics_info()**
- Domain statistics and capabilities
- Composition partner guidance

**list_spark_sources(category)**
- Browse available sources by category

**list_flow_patterns(category)**
- Browse available patterns by category

## Usage Examples

### Example 1: Basic Enhancement
```python
result = enhance_spark_dynamics(
    base_prompt="woman surrounded by sparks",
    source="steel_wool_0000",
    flow_pattern="circular_overhead",
    intensity=0.5
)
# Returns: "woman surrounded by sparks, circular shower of golden sparks 
# radiating outward at 3.0-meter radius, individual particle trails visible,
# 1800K color temperature (golden-orange spectrum), ballistic trajectories 
# with 5.5 m/s initial velocity, 10-second persistence creating sustained 
# luminous sphere, sparse density distribution..."
```

### Example 2: Willow Firework
```python
params = extract_physical_parameters(
    source="firework_shell",
    flow_pattern="willow_droop",
    intensity=0.7
)
# Returns complete physical specification:
# {
#   "color_temp_kelvin": 1900,
#   "emission_angle_degrees": 360,
#   "particle_velocity_ms": 21.5,
#   "travel_distance_meters": 47.5,
#   "burn_rate_seconds": 10.5,
#   "density_gradient": "dispersed",
#   "boundary_coherence": 0.3,
#   ...
# }
```

### Example 3: Industrial Grinder Sparks
```python
source_info = classify_spark_source(
    description="angle grinder cutting steel",
    prefer_category="industrial"
)
# Returns:
# {
#   "source_type": "angle_grinder",
#   "ignition_temp_kelvin": 1373,
#   "color_temp_kelvin": 1900,
#   "particle_velocity_ms": 14.0,
#   "travel_distance_meters": 7.5,
#   "emission_pattern": "radial_burst",
#   ...
# }
```

## Composition with Other Domains

### quantum-zx
- Analyze flow structure as directed graphs
- Identify attractors (ignition points, stable burn regions)
- Verify flow coherence
- Detect singularities (phase transitions)

### catastrophe-morph
- Map ignition as fold catastrophe
- Analyze explosion as cusp catastrophe
- Model dispersion as butterfly catastrophe
- Visualize decay gradients

### diatom-morph
- Fine particle structure detail
- Radial symmetry patterns
- Optical effects from particle arrays

### portrait/figure domains
- Subject transformation (dissolution, emergence)
- Spatial relationships
- Light source integration
- Compositional balance

## Installation

### Local Development
```bash
pip install -e ".[dev]"
python -m spark_dynamics_mcp
```

### FastMCP Cloud Deployment
```bash
fastmcp install spark-dynamics-mcp
fastmcp deploy spark-dynamics-mcp
```

**Entry Point:** `server.py:mcp`

## Physical Constants Reference

- Steel wool burn: 700°C / 1300°F / 973K
- Grinder sparks: 600-1100°C / 1100-2000°F
- Pyrotechnics: 1500-2000°C / 2700-3600°F
- Welding arc: 2800°C / 5000°F / 3073K
- Thermite: 2500°C / 4500°F / 2773K

## Research Sources

- Consumer pyrotechnics (Class 1.4G standards)
- Steel wool photography techniques (0000 grade)
- Industrial spark testing (metal identification)
- Stage pyrotechnics (gerb specifications)
- Blackbody radiation (color-temperature mapping)

## License

MIT License - Copyright (c) 2026 Dal Marsters / Lushy.ai

## Author

Dal Marsters (dal@lushy.ai)
Co-founder, Lushy - AI Workflow Platform
