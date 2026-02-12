"""
Spark Dynamics MCP Server

Deterministic visual vocabulary for spark, ember, and particle combustion dynamics
based on established pyrotechnic classification, steel wool photography, and 
industrial metalworking spark patterns.

Architecture: 3-layer cost optimization
- Layer 1: Deterministic taxonomy (0 tokens)
- Layer 2: Parameter mapping (0 tokens)  
- Layer 3: Prompt enhancement (0 tokens)

Phase 2.6: Rhythmic preset composition (temporal oscillations between spark states)
Phase 2.7: Attractor visualization prompt generation (parameter → visual keywords)

Total cost: 0 tokens per enhancement
"""

from fastmcp import FastMCP
from typing import Dict, List, Any, Optional, Tuple
import math
import json

mcp = FastMCP("Spark Dynamics")

# ============================================================================
# LAYER 1: DETERMINISTIC TAXONOMY
# ============================================================================

SPARK_SOURCES = {
    # Pyrotechnic Sources
    "fountain": {
        "category": "pyrotechnic",
        "description": "Vertical column spray, laminar core with turbulent edges",
        "burn_duration_seconds": (5, 15),
        "ignition_temp_kelvin": 2000,
        "color_temp_kelvin": 2200,
        "particle_velocity_ms": (3, 8),
        "travel_distance_meters": (2, 5),
        "emission_pattern": "vertical_column",
        "density": "saturated"
    },
    "sparkler": {
        "category": "pyrotechnic",
        "description": "Sustained cone emission, moderate velocity, handheld",
        "burn_duration_seconds": (30, 60),
        "ignition_temp_kelvin": 1800,
        "color_temp_kelvin": 2000,
        "particle_velocity_ms": (1, 3),
        "travel_distance_meters": (0.3, 0.8),
        "emission_pattern": "cone",
        "density": "dense"
    },
    "steel_wool_0000": {
        "category": "pyrotechnic",
        "description": "Fine grade steel wool, maximum spark count, rapid burn",
        "burn_duration_seconds": (8, 12),
        "ignition_temp_kelvin": 973,
        "color_temp_kelvin": 1800,
        "particle_velocity_ms": (4, 7),
        "travel_distance_meters": (2, 4),
        "emission_pattern": "radial_symmetric",
        "density": "sparse"
    },
    "steel_wool_medium": {
        "category": "pyrotechnic",
        "description": "Medium grade steel wool, longer burn, fewer sparks",
        "burn_duration_seconds": (15, 20),
        "ignition_temp_kelvin": 973,
        "color_temp_kelvin": 1800,
        "particle_velocity_ms": (3, 6),
        "travel_distance_meters": (2, 3),
        "emission_pattern": "radial_symmetric",
        "density": "sparse"
    },
    "firework_shell": {
        "category": "pyrotechnic",
        "description": "Aerial burst source for willow, brocade, comet patterns",
        "burn_duration_seconds": (3, 15),
        "ignition_temp_kelvin": 2200,
        "color_temp_kelvin": 1900,
        "particle_velocity_ms": (15, 25),
        "travel_distance_meters": (30, 60),
        "emission_pattern": "spherical_burst",
        "density": "dispersed"
    },
    "roman_candle": {
        "category": "pyrotechnic",
        "description": "Sequential ejection, timed spacing, multiple shots",
        "burn_duration_seconds": (10, 30),
        "ignition_temp_kelvin": 2000,
        "color_temp_kelvin": 2100,
        "particle_velocity_ms": (5, 12),
        "travel_distance_meters": (5, 15),
        "emission_pattern": "sequential_vertical",
        "density": "moderate"
    },
    "mine": {
        "category": "pyrotechnic",
        "description": "Ground-based vertical spray burst",
        "burn_duration_seconds": (2, 5),
        "ignition_temp_kelvin": 2100,
        "color_temp_kelvin": 2000,
        "particle_velocity_ms": (10, 20),
        "travel_distance_meters": (5, 15),
        "emission_pattern": "vertical_spray",
        "density": "saturated"
    },
    "gerb_fast": {
        "category": "pyrotechnic_stage",
        "description": "Controlled plume, short duration, stage pyrotechnics",
        "burn_duration_seconds": (1, 3),
        "ignition_temp_kelvin": 2000,
        "color_temp_kelvin": 2200,
        "particle_velocity_ms": (8, 15),
        "travel_distance_meters": (3, 8),
        "emission_pattern": "controlled_plume",
        "density": "dense"
    },
    "gerb_duration": {
        "category": "pyrotechnic_stage",
        "description": "Sustained controlled plume, stage pyrotechnics",
        "burn_duration_seconds": (5, 15),
        "ignition_temp_kelvin": 2000,
        "color_temp_kelvin": 2200,
        "particle_velocity_ms": (5, 12),
        "travel_distance_meters": (3, 8),
        "emission_pattern": "controlled_plume",
        "density": "moderate"
    },
    
    # Industrial/Mechanical Sources
    "angle_grinder": {
        "category": "industrial",
        "description": "Radial burst from contact point, 35-foot travel range",
        "burn_duration_seconds": (0.3, 0.8),
        "ignition_temp_kelvin": 1373,
        "color_temp_kelvin": 1900,
        "particle_velocity_ms": (10, 18),
        "travel_distance_meters": (3, 12),
        "emission_pattern": "radial_burst",
        "density": "saturated"
    },
    "welding_smaw": {
        "category": "industrial",
        "description": "Stick welding, abundant sparks and spatter",
        "burn_duration_seconds": (0.5, 2),
        "ignition_temp_kelvin": 3073,
        "color_temp_kelvin": 2800,
        "particle_velocity_ms": (2, 8),
        "travel_distance_meters": (0.5, 2),
        "emission_pattern": "arc_spatter",
        "density": "dense"
    },
    "welding_mig": {
        "category": "industrial",
        "description": "MIG/GMAW, moderate sparks, controlled transfer",
        "burn_duration_seconds": (0.3, 1),
        "ignition_temp_kelvin": 3073,
        "color_temp_kelvin": 2800,
        "particle_velocity_ms": (1, 5),
        "travel_distance_meters": (0.3, 1),
        "emission_pattern": "controlled_spray",
        "density": "moderate"
    },
    "welding_tig": {
        "category": "industrial",
        "description": "TIG/GTAW, minimal sparks, precise arc",
        "burn_duration_seconds": (0.1, 0.5),
        "ignition_temp_kelvin": 3073,
        "color_temp_kelvin": 3000,
        "particle_velocity_ms": (0.5, 2),
        "travel_distance_meters": (0.1, 0.5),
        "emission_pattern": "minimal_point",
        "density": "sparse"
    },
    "metal_cutting": {
        "category": "industrial",
        "description": "Friction-generated, directional spray",
        "burn_duration_seconds": (0.5, 2),
        "ignition_temp_kelvin": 1473,
        "color_temp_kelvin": 1900,
        "particle_velocity_ms": (8, 15),
        "travel_distance_meters": (2, 8),
        "emission_pattern": "directional_spray",
        "density": "dense"
    },
    
    # Natural/Chemical Sources
    "campfire_ember": {
        "category": "natural",
        "description": "Rising updraft, natural convection",
        "burn_duration_seconds": (10, 30),
        "ignition_temp_kelvin": 1073,
        "color_temp_kelvin": 1500,
        "particle_velocity_ms": (0.5, 2),
        "travel_distance_meters": (1, 5),
        "emission_pattern": "updraft_column",
        "density": "sparse"
    },
    "lighter_flint": {
        "category": "ignition",
        "description": "Brief flash, sparse particles, low energy",
        "burn_duration_seconds": (0.1, 0.3),
        "ignition_temp_kelvin": 1800,
        "color_temp_kelvin": 2000,
        "particle_velocity_ms": (1, 3),
        "travel_distance_meters": (0.1, 0.3),
        "emission_pattern": "brief_flash",
        "density": "sparse"
    },
    "thermite": {
        "category": "chemical",
        "description": "Intense heat, molten metal droplets",
        "burn_duration_seconds": (5, 15),
        "ignition_temp_kelvin": 2773,
        "color_temp_kelvin": 2800,
        "particle_velocity_ms": (1, 5),
        "travel_distance_meters": (0.5, 2),
        "emission_pattern": "molten_cascade",
        "density": "dense"
    }
}

FLOW_PATTERNS = {
    # Established Pyrotechnic Patterns
    "fountain_vertical": {
        "category": "pyrotechnic",
        "description": "Vertical column, laminar core + turbulent edges",
        "primary_vector": "vertical_up",
        "trajectory_type": "laminar",
        "distribution": "core_dense",
        "geometry": "cylindrical_column"
    },
    "willow_droop": {
        "category": "pyrotechnic",
        "description": "Long-burning trails (10+ sec), drooping cascade form",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "dispersed",
        "geometry": "drooping_cascade",
        "persistence_seconds": 12
    },
    "brocade_lace": {
        "category": "pyrotechnic",
        "description": "Silver spider-like lace effect, brighter than willow",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "dispersed",
        "geometry": "lace_pattern",
        "persistence_seconds": 8
    },
    "comet_trail": {
        "category": "pyrotechnic",
        "description": "Single projectile with persistent spark trail",
        "primary_vector": "vertical_up",
        "trajectory_type": "ballistic",
        "distribution": "linear_trail",
        "geometry": "single_trajectory"
    },
    "palm_tree": {
        "category": "pyrotechnic",
        "description": "Rising tail (trunk) + spreading fronds (brocade/willow)",
        "primary_vector": "vertical_up",
        "trajectory_type": "ballistic",
        "distribution": "trunk_and_fronds",
        "geometry": "palm_structure"
    },
    "chrysanthemum_burst": {
        "category": "pyrotechnic",
        "description": "Spherical pattern, long trailing stars",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "spherical_symmetric",
        "geometry": "sphere"
    },
    "peony_sphere": {
        "category": "pyrotechnic",
        "description": "Spherical burst, colored stars, no trails",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "spherical_symmetric",
        "geometry": "sphere"
    },
    "crossette_split": {
        "category": "pyrotechnic",
        "description": "Comet splitting into multiple trajectories (cross shape)",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "cross_pattern",
        "geometry": "cruciform"
    },
    "cascade_waterfall": {
        "category": "pyrotechnic",
        "description": "Downward-flowing trails, gravity-dominant",
        "primary_vector": "vertical_down",
        "trajectory_type": "ballistic",
        "distribution": "curtain_flow",
        "geometry": "waterfall"
    },
    "horsetail_pour": {
        "category": "pyrotechnic",
        "description": "Soft gold/silver stars pouring downward",
        "primary_vector": "vertical_down",
        "trajectory_type": "ballistic",
        "distribution": "dispersed",
        "geometry": "cascade"
    },
    "kamuro_willow": {
        "category": "pyrotechnic",
        "description": "Japanese-style large willow, very long persistence (20+ sec)",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "dispersed",
        "geometry": "drooping_cascade",
        "persistence_seconds": 20
    },
    "mine_spray": {
        "category": "pyrotechnic",
        "description": "Vertical spray burst from ground level",
        "primary_vector": "vertical_up",
        "trajectory_type": "ballistic",
        "distribution": "fan_spray",
        "geometry": "cone"
    },
    "strobe_pulse": {
        "category": "pyrotechnic",
        "description": "Pulsating/blinking effect, rapid on/off",
        "primary_vector": "varies",
        "trajectory_type": "varies",
        "distribution": "varies",
        "geometry": "pulsed",
        "temporal_mode": "pulsed"
    },
    "timerain": {
        "category": "pyrotechnic",
        "description": "Large slow-burning stars, glittering shower descent",
        "primary_vector": "vertical_down",
        "trajectory_type": "ballistic",
        "distribution": "dispersed",
        "geometry": "rain_shower"
    },
    
    # Steel Wool Spinning Patterns
    "circular_overhead": {
        "category": "steel_wool",
        "description": "Full sphere or disc from overhead spinning",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "spherical_shell",
        "geometry": "sphere"
    },
    "horizontal_disc": {
        "category": "steel_wool",
        "description": "Flat circular plane from horizontal spin",
        "primary_vector": "horizontal",
        "trajectory_type": "ballistic",
        "distribution": "circular_plane",
        "geometry": "disc"
    },
    "figure_eight": {
        "category": "steel_wool",
        "description": "Lemniscate/infinity symbol trajectory",
        "primary_vector": "horizontal",
        "trajectory_type": "ballistic",
        "distribution": "lemniscate",
        "geometry": "figure_eight"
    },
    "pendulum_arc": {
        "category": "steel_wool",
        "description": "Swinging arc/semicircle motion",
        "primary_vector": "diagonal",
        "trajectory_type": "ballistic",
        "distribution": "arc",
        "geometry": "semicircle"
    },
    "vertical_plane": {
        "category": "steel_wool",
        "description": "Spinning on vertical axis, creates wall effect",
        "primary_vector": "vertical_up",
        "trajectory_type": "ballistic",
        "distribution": "planar_vertical",
        "geometry": "vertical_wall"
    },
    "spiral_helix": {
        "category": "steel_wool",
        "description": "Walking while spinning, creates helical trail",
        "primary_vector": "horizontal",
        "trajectory_type": "ballistic",
        "distribution": "helical",
        "geometry": "helix"
    },
    
    # Industrial/Mechanical Patterns
    "radial_burst": {
        "category": "industrial",
        "description": "Concentrated spray from single contact point",
        "primary_vector": "radial_outward",
        "trajectory_type": "ballistic",
        "distribution": "cone",
        "geometry": "cone"
    },
    "directional_spray": {
        "category": "industrial",
        "description": "Following tool rotation vector",
        "primary_vector": "directional",
        "trajectory_type": "ballistic",
        "distribution": "fan",
        "geometry": "directional_fan"
    },
    "arc_spatter": {
        "category": "industrial",
        "description": "Welding spatter pattern, semi-random distribution",
        "primary_vector": "radial_outward",
        "trajectory_type": "turbulent",
        "distribution": "random_spray",
        "geometry": "irregular"
    }
}

TRAJECTORY_TYPES = {
    "ballistic": "Parabolic trajectories, gravity-dominant, predictable decay",
    "turbulent": "Chaotic deviation, eddy formation, unpredictable paths",
    "laminar": "Parallel flow lines, minimal mixing, ordered streams",
    "vortex": "Rotational flow, centrifugal force, spiral geometry",
    "updraft": "Buoyancy-driven, convection currents, rising motion",
    "cascade": "Waterfall effect, momentum transfer, downward flow"
}

DENSITY_CLASSES = {
    "sparse": {
        "particles_per_cm3": 0.3,
        "description": "Wide spacing, individual particles visible",
        "visibility": "distinct_trails"
    },
    "moderate": {
        "particles_per_cm3": 1.0,
        "description": "Medium density, trails partially merged",
        "visibility": "overlapping_trails"
    },
    "dense": {
        "particles_per_cm3": 2.0,
        "description": "High concentration, merged appearance in core",
        "visibility": "dense_core"
    },
    "saturated": {
        "particles_per_cm3": 3.0,
        "description": "Maximum density, complete trail merger",
        "visibility": "solid_appearance"
    }
}

TEMPORAL_PHASES = {
    "ignition": {
        "description": "Point source, maximum energy concentration",
        "typical_duration_seconds": 0.1
    },
    "expansion": {
        "description": "Rapid acceleration, peak velocity",
        "typical_duration_seconds": 0.3
    },
    "sustained_burn": {
        "description": "Equilibrium state, stable flow pattern",
        "typical_duration_seconds": 8.0
    },
    "decay": {
        "description": "Cooling gradient, trajectory elongation",
        "typical_duration_seconds": 1.5
    },
    "extinction": {
        "description": "Final embers, minimal luminosity",
        "typical_duration_seconds": 0.1
    }
}

# ============================================================================
# LAYER 2: DETERMINISTIC PARAMETER MAPPING
# ============================================================================

def classify_spark_source_impl(
    description: str,
    prefer_category: Optional[str] = None
) -> Dict[str, Any]:
    """
    Classify spark source from description and extract physical properties.
    
    Pure Layer 2 deterministic operation. Analyzes description text and maps to
    established spark source taxonomy with complete physical parameters.
    
    Args:
        description: User's description of spark source or desired effect
        prefer_category: Optional category filter ("pyrotechnic", "industrial", "natural")
    
    Returns:
        Complete source specification with physical properties
        
    Cost: 0 tokens (keyword matching + dictionary lookup)
    
    Example:
        >>> classify_spark_source("steel wool photography spinning")
        {
            "source_type": "steel_wool_0000",
            "source_category": "pyrotechnic",
            "burn_duration_seconds": 10,
            "ignition_temp_kelvin": 973,
            "color_temp_kelvin": 1800,
            "particle_velocity_ms": 5.5,
            "travel_distance_meters": 3.0,
            "emission_pattern": "radial_symmetric",
            "density": "sparse"
        }
    """
    description_lower = description.lower()
    
    # Keyword-based classification
    keyword_map = {
        "steel wool": ["steel_wool_0000", "steel_wool_medium"],
        "sparkler": ["sparkler"],
        "fountain": ["fountain"],
        "willow": ["firework_shell"],
        "brocade": ["firework_shell"],
        "grinder": ["angle_grinder"],
        "grinding": ["angle_grinder"],
        "welding": ["welding_smaw", "welding_mig", "welding_tig"],
        "tig": ["welding_tig"],
        "mig": ["welding_mig"],
        "stick": ["welding_smaw"],
        "firework": ["firework_shell"],
        "mine": ["mine"],
        "roman candle": ["roman_candle"],
        "campfire": ["campfire_ember"],
        "lighter": ["lighter_flint"],
        "thermite": ["thermite"],
        "gerb": ["gerb_fast", "gerb_duration"]
    }
    
    candidates = []
    for keyword, sources in keyword_map.items():
        if keyword in description_lower:
            candidates.extend(sources)
    
    # Filter by category if specified
    if prefer_category:
        candidates = [
            s for s in candidates 
            if SPARK_SOURCES[s]["category"] == prefer_category
        ]
    
    # Default to steel wool if no match
    if not candidates:
        candidates = ["steel_wool_0000"]
    
    # Use first candidate
    source_type = candidates[0]
    source_data = SPARK_SOURCES[source_type]
    
    # Extract numeric values (use midpoint of ranges)
    def get_value(key):
        val = source_data[key]
        if isinstance(val, tuple):
            return (val[0] + val[1]) / 2
        return val
    
    return {
        "source_type": source_type,
        "source_category": source_data["category"],
        "description": source_data["description"],
        "burn_duration_seconds": get_value("burn_duration_seconds"),
        "ignition_temp_kelvin": source_data["ignition_temp_kelvin"],
        "color_temp_kelvin": source_data["color_temp_kelvin"],
        "particle_velocity_ms": get_value("particle_velocity_ms"),
        "travel_distance_meters": get_value("travel_distance_meters"),
        "emission_pattern": source_data["emission_pattern"],
        "density": source_data["density"]
    }


@mcp.tool()
def classify_spark_source(
    description: str,
    prefer_category: Optional[str] = None
) -> Dict[str, Any]:
    """
    Classify spark source from description and extract physical properties.
    
    Pure Layer 2 deterministic operation. Analyzes description text and maps to
    established spark source taxonomy with complete physical parameters.
    
    Args:
        description: User's description of spark source or desired effect
        prefer_category: Optional category filter ("pyrotechnic", "industrial", "natural")
    
    Returns:
        Complete source specification with physical properties
        
    Cost: 0 tokens (keyword matching + dictionary lookup)
    
    Example:
        >>> classify_spark_source("steel wool photography spinning")
        {
            "source_type": "steel_wool_0000",
            "source_category": "pyrotechnic",
            "burn_duration_seconds": 10,
            "ignition_temp_kelvin": 973,
            "color_temp_kelvin": 1800,
            "particle_velocity_ms": 5.5,
            "travel_distance_meters": 3.0,
            "emission_pattern": "radial_symmetric",
            "density": "sparse"
        }
    """
    return classify_spark_source_impl(description, prefer_category)


def map_flow_pattern_impl(
    description: str,
    source_type: Optional[str] = None
) -> Dict[str, Any]:
    """
    Map flow pattern from description to established taxonomy.
    
    Pure Layer 2 deterministic operation. Analyzes description and returns
    complete flow pattern specification with geometry and dynamics.
    
    Args:
        description: Description of desired flow pattern/visual effect
        source_type: Optional source type to constrain pattern options
    
    Returns:
        Flow pattern specification with trajectory, distribution, geometry
        
    Cost: 0 tokens (keyword matching + dictionary lookup)
    
    Example:
        >>> map_flow_pattern("drooping golden trails like willow tree")
        {
            "pattern_name": "willow_droop",
            "category": "pyrotechnic",
            "primary_vector": "radial_outward",
            "trajectory_type": "ballistic",
            "distribution": "dispersed",
            "geometry": "drooping_cascade",
            "persistence_seconds": 12
        }
    """
    description_lower = description.lower()
    
    # Keyword-based pattern matching
    keyword_map = {
        "willow": "willow_droop",
        "droop": "willow_droop",
        "brocade": "brocade_lace",
        "lace": "brocade_lace",
        "fountain": "fountain_vertical",
        "vertical": "fountain_vertical",
        "column": "fountain_vertical",
        "comet": "comet_trail",
        "trail": "comet_trail",
        "palm": "palm_tree",
        "chrysanthemum": "chrysanthemum_burst",
        "peony": "peony_sphere",
        "sphere": "peony_sphere",
        "crossette": "crossette_split",
        "cascade": "cascade_waterfall",
        "waterfall": "cascade_waterfall",
        "circular": "circular_overhead",
        "overhead": "circular_overhead",
        "horizontal": "horizontal_disc",
        "figure eight": "figure_eight",
        "infinity": "figure_eight",
        "pendulum": "pendulum_arc",
        "arc": "pendulum_arc",
        "spiral": "spiral_helix",
        "helix": "spiral_helix",
        "radial": "radial_burst",
        "burst": "radial_burst",
        "spray": "directional_spray"
    }
    
    pattern_name = None
    for keyword, pattern in keyword_map.items():
        if keyword in description_lower:
            pattern_name = pattern
            break
    
    # Default based on source type
    if not pattern_name:
        if source_type and source_type in SPARK_SOURCES:
            source_data = SPARK_SOURCES[source_type]
            if source_data["category"] == "industrial":
                pattern_name = "radial_burst"
            elif "steel_wool" in source_type:
                pattern_name = "circular_overhead"
            else:
                pattern_name = "fountain_vertical"
        else:
            pattern_name = "radial_burst"
    
    pattern_data = FLOW_PATTERNS[pattern_name]
    
    result = {
        "pattern_name": pattern_name,
        "category": pattern_data["category"],
        "description": pattern_data["description"],
        "primary_vector": pattern_data["primary_vector"],
        "trajectory_type": pattern_data["trajectory_type"],
        "distribution": pattern_data["distribution"],
        "geometry": pattern_data["geometry"]
    }
    
    if "persistence_seconds" in pattern_data:
        result["persistence_seconds"] = pattern_data["persistence_seconds"]
    
    return result


@mcp.tool()
def extract_physical_parameters(
    source: str,
    flow_pattern: str,
    intensity: float = 0.5
) -> Dict[str, Any]:
    """
    Extract complete physical parameters for spark dynamics.
    
    Pure Layer 2 deterministic operation. Combines source properties with
    flow pattern to generate complete measurable physical specification.
    
    Args:
        source: Source type from classify_spark_source
        flow_pattern: Pattern name from map_flow_pattern
        intensity: Scale factor 0.0-1.0 for adjusting ranges (default: 0.5)
    
    Returns:
        Complete physical specification with all measurable parameters
        
    Cost: 0 tokens (arithmetic + dictionary lookup)
    
    Example:
        >>> extract_physical_parameters("angle_grinder", "radial_burst", 0.7)
        {
            "source": "angle_grinder",
            "flow_pattern": "radial_burst",
            "ignition_temp_kelvin": 1373,
            "color_temp_kelvin": 1900,
            "emission_angle_degrees": 90,
            "particle_velocity_ms": 15.6,
            "travel_distance_meters": 9.1,
            "burn_rate_seconds": 0.63,
            "density_gradient": "saturated",
            "boundary_coherence": 0.8,
            "spectral_range": "monochrome_orange"
        }
    """
    if source not in SPARK_SOURCES:
        source = "steel_wool_0000"  # Default
    
    if flow_pattern not in FLOW_PATTERNS:
        flow_pattern = "radial_burst"  # Default
    
    source_data = SPARK_SOURCES[source]
    pattern_data = FLOW_PATTERNS[flow_pattern]
    
    # Calculate values using intensity to scale ranges
    def calc_value(key):
        val = source_data[key]
        if isinstance(val, tuple):
            return val[0] + intensity * (val[1] - val[0])
        return val
    
    # Determine emission angle from pattern geometry
    emission_angles = {
        "sphere": 360,
        "cylindrical_column": 30,
        "cone": 90,
        "disc": 180,
        "directional_fan": 60,
        "vertical_wall": 180
    }
    geometry = pattern_data.get("geometry", "cone")
    emission_angle = emission_angles.get(geometry, 90)
    
    # Determine boundary coherence (sharp vs diffuse edges)
    boundary_coherence_map = {
        "industrial": 0.8,  # Sharp edges
        "pyrotechnic": 0.3,  # Soft edges
        "steel_wool": 0.3,  # Soft edges
        "natural": 0.1  # Very soft
    }
    category = source_data["category"]
    base_category = category.split("_")[0]  # Handle "pyrotechnic_stage"
    boundary_coherence = boundary_coherence_map.get(base_category, 0.5)
    
    # Spectral range determination
    color_temp = source_data["color_temp_kelvin"]
    if color_temp < 1500:
        spectral_range = "deep_red_orange"
    elif color_temp < 2000:
        spectral_range = "orange_yellow"
    elif color_temp < 2500:
        spectral_range = "yellow_white"
    else:
        spectral_range = "brilliant_white"
    
    return {
        "source": source,
        "flow_pattern": flow_pattern,
        "ignition_temp_kelvin": source_data["ignition_temp_kelvin"],
        "color_temp_kelvin": source_data["color_temp_kelvin"],
        "emission_angle_degrees": emission_angle,
        "particle_velocity_ms": round(calc_value("particle_velocity_ms"), 1),
        "travel_distance_meters": round(calc_value("travel_distance_meters"), 1),
        "burn_rate_seconds": round(calc_value("burn_duration_seconds"), 2),
        "density_gradient": source_data["density"],
        "boundary_coherence": boundary_coherence,
        "spectral_range": spectral_range,
        "trajectory_type": pattern_data["trajectory_type"],
        "primary_vector": pattern_data["primary_vector"],
        "geometry": pattern_data["geometry"]
    }


@mcp.tool()
def analyze_temporal_phase(
    source: str,
    capture_moment: str = "sustained_burn"
) -> Dict[str, Any]:
    """
    Analyze temporal phase structure for spark dynamics.
    
    Pure Layer 2 deterministic operation. Returns phase timing breakdown
    and characteristics for the specified capture moment.
    
    Args:
        source: Source type from classify_spark_source
        capture_moment: Which phase to capture ("ignition", "expansion", 
                       "sustained_burn", "decay", "extinction")
    
    Returns:
        Complete temporal phase structure with timing
        
    Cost: 0 tokens (dictionary lookup + arithmetic)
    
    Example:
        >>> analyze_temporal_phase("steel_wool_0000", "sustained_burn")
        {
            "capture_phase": "sustained_burn",
            "total_duration_seconds": 10.0,
            "phase_structure": {
                "ignition": {"duration_seconds": 0.1, "description": "..."},
                "expansion": {"duration_seconds": 0.3, "description": "..."},
                "sustained_burn": {"duration_seconds": 8.0, "description": "..."},
                "decay": {"duration_seconds": 1.5, "description": "..."},
                "extinction": {"duration_seconds": 0.1, "description": "..."}
            }
        }
    """
    if source not in SPARK_SOURCES:
        source = "steel_wool_0000"
    
    source_data = SPARK_SOURCES[source]
    burn_duration = source_data["burn_duration_seconds"]
    if isinstance(burn_duration, tuple):
        total_duration = (burn_duration[0] + burn_duration[1]) / 2
    else:
        total_duration = burn_duration
    
    # Scale phase durations based on total burn time
    scale_factor = total_duration / 10.0  # Normalized to 10-second reference
    
    phase_structure = {}
    for phase_name, phase_data in TEMPORAL_PHASES.items():
        duration = phase_data["typical_duration_seconds"] * scale_factor
        phase_structure[phase_name] = {
            "duration_seconds": round(duration, 2),
            "description": phase_data["description"]
        }
    
    return {
        "capture_phase": capture_moment,
        "total_duration_seconds": round(total_duration, 1),
        "phase_structure": phase_structure,
        "recommended_exposure": _calculate_exposure_time(
            source_data["category"], 
            capture_moment
        )
    }


def _calculate_exposure_time(category: str, phase: str) -> Dict[str, Any]:
    """Helper to recommend camera exposure settings."""
    if phase == "ignition":
        return {
            "exposure_type": "frozen_moment",
            "shutter_speed_seconds": 0.001,
            "description": "Fast shutter to freeze initial burst"
        }
    elif phase == "sustained_burn":
        return {
            "exposure_type": "frozen_moment",
            "shutter_speed_seconds": 0.01,
            "description": "Moderate speed to freeze particle trails"
        }
    elif category == "industrial":
        return {
            "exposure_type": "frozen_moment",
            "shutter_speed_seconds": 0.002,
            "description": "Very fast to freeze high-velocity sparks"
        }
    else:
        return {
            "exposure_type": "long_exposure",
            "shutter_speed_seconds": 15.0,
            "description": "Long exposure to capture full trail persistence"
        }


# ============================================================================
# LAYER 3: PROMPT ENHANCEMENT
# ============================================================================

@mcp.tool()
def enhance_spark_dynamics(
    base_prompt: str,
    source: Optional[str] = None,
    flow_pattern: Optional[str] = None,
    intensity: float = 0.5,
    emphasis: str = "balanced"
) -> str:
    """
    Apply spark dynamics enhancement to prompt.
    
    Layer 3 deterministic prompt augmentation. Transforms base prompt with
    precise geometric and physical specifications for spark dynamics.
    
    Args:
        base_prompt: Initial prompt or previous layer output
        source: Optional source type (auto-detected if not provided)
        flow_pattern: Optional pattern name (auto-detected if not provided)
        intensity: Scale factor 0.0-1.0 (default: 0.5)
        emphasis: Enhancement focus ("geometric", "spectral", "temporal", "balanced")
    
    Returns:
        Enhanced prompt with spark dynamics vocabulary
        
    Cost: 0 tokens (string concatenation)
    
    Example:
        >>> enhance_spark_dynamics(
        ...     "woman surrounded by sparks",
        ...     source="steel_wool_0000",
        ...     flow_pattern="circular_overhead"
        ... )
        "woman surrounded by sparks, circular shower of golden sparks radiating
        outward at 3.0-meter radius, individual particle trails visible against
        dark background, 0000-grade steel wool characteristics with 1800K color
        temperature (deep orange spectrum), particles following ballistic
        trajectories with 5.5 m/s initial velocity, 10-second burn persistence
        creating sustained luminous sphere, sparse density distribution..."
    """
    # Auto-detect source and pattern if not provided
    if not source:
        source_result = classify_spark_source(base_prompt)
        source = source_result["source_type"]
    
    if not flow_pattern:
        pattern_result = map_flow_pattern(base_prompt, source)
        flow_pattern = pattern_result["pattern_name"]
    
    # Get complete physical parameters
    params = extract_physical_parameters(source, flow_pattern, intensity)
    
    # Build enhancement based on emphasis
    enhancements = []
    
    if emphasis in ["geometric", "balanced"]:
        geom = _build_geometric_spec(params, flow_pattern)
        enhancements.append(geom)
    
    if emphasis in ["spectral", "balanced"]:
        spec = _build_spectral_spec(params)
        enhancements.append(spec)
    
    if emphasis in ["temporal", "balanced"]:
        temp = _build_temporal_spec(params, source)
        enhancements.append(temp)
    
    # Combine base prompt with enhancements
    enhancement_text = ", ".join(enhancements)
    
    if base_prompt.strip().endswith(","):
        return f"{base_prompt} {enhancement_text}"
    else:
        return f"{base_prompt}, {enhancement_text}"


def _build_geometric_spec(params: Dict[str, Any], flow_pattern: str) -> str:
    """Build geometric specification text."""
    geometry = params["geometry"]
    angle = params["emission_angle_degrees"]
    distance = params["travel_distance_meters"]
    velocity = params["particle_velocity_ms"]
    vector = params["primary_vector"]
    
    # Describe pattern geometry
    pattern_desc = FLOW_PATTERNS[flow_pattern]["description"]
    
    # Describe vector direction
    vector_desc = {
        "vertical_up": "upward vertical axis",
        "vertical_down": "downward cascade",
        "radial_outward": "radially outward from center",
        "horizontal": "horizontal plane",
        "diagonal": "diagonal trajectory"
    }.get(vector, "directional flow")
    
    # Compose geometric specification
    parts = [
        f"{pattern_desc}",
        f"{angle}-degree emission pattern",
        f"particles traveling on {vector_desc}",
        f"{velocity} m/s initial velocity",
        f"{distance}-meter maximum range"
    ]
    
    return ", ".join(parts)


def _build_spectral_spec(params: Dict[str, Any]) -> str:
    """Build spectral/color specification text."""
    color_temp = params["color_temp_kelvin"]
    spectral_range = params["spectral_range"]
    
    # Map color temperature to descriptive text
    color_desc = {
        "deep_red_orange": "deep red-orange glow (campfire embers)",
        "orange_yellow": "golden-orange spectrum (steel wool, sparklers)",
        "yellow_white": "bright yellow-white (pyrotechnic fountains)",
        "brilliant_white": "brilliant white-hot (welding, thermite)"
    }.get(spectral_range, "luminous emission")
    
    return f"{color_temp}K color temperature ({color_desc})"


def _build_temporal_spec(params: Dict[str, Any], source: str) -> str:
    """Build temporal/persistence specification text."""
    burn_time = params["burn_rate_seconds"]
    density = params["density_gradient"]
    coherence = params["boundary_coherence"]
    
    # Describe density characteristics
    density_data = DENSITY_CLASSES.get(density, DENSITY_CLASSES["moderate"])
    density_desc = density_data["description"]
    
    # Describe edge quality
    if coherence > 0.7:
        edge_desc = "sharp boundary definition"
    elif coherence > 0.4:
        edge_desc = "moderate edge softness"
    else:
        edge_desc = "soft gradient falloff at edges"
    
    parts = [
        f"{burn_time}-second persistence",
        f"{density} density ({density_desc})",
        edge_desc
    ]
    
    return ", ".join(parts)


@mcp.tool()
def list_spark_sources(category: Optional[str] = None) -> Dict[str, Any]:
    """
    List available spark sources with specifications.
    
    Args:
        category: Optional filter ("pyrotechnic", "industrial", "natural", "chemical")
    
    Returns:
        Dictionary of spark sources with complete specifications
        
    Cost: 0 tokens (dictionary filter)
    """
    if category:
        sources = {
            k: v for k, v in SPARK_SOURCES.items()
            if v["category"] == category or v["category"].startswith(category)
        }
    else:
        sources = SPARK_SOURCES
    
    return {
        "category_filter": category,
        "count": len(sources),
        "sources": sources
    }


@mcp.tool()
def list_flow_patterns(category: Optional[str] = None) -> Dict[str, Any]:
    """
    List available flow patterns with specifications.
    
    Args:
        category: Optional filter ("pyrotechnic", "steel_wool", "industrial")
    
    Returns:
        Dictionary of flow patterns with complete specifications
        
    Cost: 0 tokens (dictionary filter)
    """
    if category:
        patterns = {
            k: v for k, v in FLOW_PATTERNS.items()
            if v["category"] == category
        }
    else:
        patterns = FLOW_PATTERNS
    
    return {
        "category_filter": category,
        "count": len(patterns),
        "patterns": patterns
    }

# ============================================================================
# PHASE 2.6: RHYTHMIC PRESET COMPOSITION
# ============================================================================
# Normalized 5D parameter space for spark dynamics morphospace.
# Each parameter maps the full taxonomy range to [0.0, 1.0].

SPARK_PARAMETER_NAMES = [
    "emission_energy",        # 0.0 = campfire ember → 1.0 = welding/thermite
    "particle_velocity",      # 0.0 = lighter flint → 1.0 = firework shell
    "spatial_spread",         # 0.0 = point source → 1.0 = full sphere
    "density_saturation",     # 0.0 = sparse → 1.0 = saturated
    "temporal_persistence"    # 0.0 = brief flash → 1.0 = kamuro willow (20s+)
]

SPARK_CANONICAL_STATES = {
    "ember_drift": {
        "emission_energy": 0.15,
        "particle_velocity": 0.10,
        "spatial_spread": 0.30,
        "density_saturation": 0.10,
        "temporal_persistence": 0.55,
        "_source_ref": "campfire_ember",
        "_description": "Slow-rising embers on updraft, deep red-orange, sparse and meditative"
    },
    "steel_wool_spin": {
        "emission_energy": 0.35,
        "particle_velocity": 0.45,
        "spatial_spread": 0.85,
        "density_saturation": 0.20,
        "temporal_persistence": 0.50,
        "_source_ref": "steel_wool_0000",
        "_description": "Classic steel wool orb, golden-orange trailing arcs, photographic long exposure"
    },
    "sparkler_cone": {
        "emission_energy": 0.40,
        "particle_velocity": 0.15,
        "spatial_spread": 0.35,
        "density_saturation": 0.65,
        "temporal_persistence": 0.80,
        "_source_ref": "sparkler",
        "_description": "Handheld sparkler, sustained dense cone, warm yellow-white"
    },
    "industrial_grind": {
        "emission_energy": 0.50,
        "particle_velocity": 0.70,
        "spatial_spread": 0.40,
        "density_saturation": 0.90,
        "temporal_persistence": 0.10,
        "_source_ref": "angle_grinder",
        "_description": "Directional high-velocity burst, saturated orange stream, sharp edges"
    },
    "pyro_fountain": {
        "emission_energy": 0.55,
        "particle_velocity": 0.50,
        "spatial_spread": 0.45,
        "density_saturation": 0.95,
        "temporal_persistence": 0.60,
        "_source_ref": "fountain",
        "_description": "Vertical column, laminar core with turbulent edges, yellow-white"
    },
    "aerial_burst": {
        "emission_energy": 0.60,
        "particle_velocity": 0.95,
        "spatial_spread": 1.00,
        "density_saturation": 0.30,
        "temporal_persistence": 0.45,
        "_source_ref": "firework_shell",
        "_description": "Spherical expansion, maximum spread, dispersed trails"
    },
    "cascade_fall": {
        "emission_energy": 0.45,
        "particle_velocity": 0.25,
        "spatial_spread": 0.60,
        "density_saturation": 0.50,
        "temporal_persistence": 0.90,
        "_source_ref": "firework_shell",
        "_description": "Gravity-dominant downward trails, willow/kamuro persistence, golden shower"
    },
    "welding_arc": {
        "emission_energy": 0.95,
        "particle_velocity": 0.30,
        "spatial_spread": 0.15,
        "density_saturation": 0.70,
        "temporal_persistence": 0.05,
        "_source_ref": "welding_smaw",
        "_description": "Intense white-hot point, concentrated spatter, brilliant arc"
    },
    "thermite_pour": {
        "emission_energy": 0.90,
        "particle_velocity": 0.20,
        "spatial_spread": 0.25,
        "density_saturation": 0.75,
        "temporal_persistence": 0.65,
        "_source_ref": "thermite",
        "_description": "Molten metal cascade, extreme heat, white-hot droplets"
    }
}


SPARK_RHYTHMIC_PRESETS = {
    "energy_sweep": {
        "state_a": "ember_drift",
        "state_b": "welding_arc",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 18,
        "description": "Thermal energy cycling from deep ember glow to brilliant arc intensity"
    },
    "density_pulse": {
        "state_a": "steel_wool_spin",
        "state_b": "pyro_fountain",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 22,
        "description": "Particle density pulsing between sparse trailing arcs and saturated column"
    },
    "velocity_ramp": {
        "state_a": "ember_drift",
        "state_b": "aerial_burst",
        "pattern": "triangular",
        "num_cycles": 2,
        "steps_per_cycle": 28,
        "description": "Particle speed ramping from gentle drift to explosive burst and back"
    },
    "scatter_cycle": {
        "state_a": "industrial_grind",
        "state_b": "aerial_burst",
        "pattern": "sinusoidal",
        "num_cycles": 4,
        "steps_per_cycle": 14,
        "description": "Spatial distribution cycling between focused stream and full spherical expansion"
    },
    "persistence_flow": {
        "state_a": "industrial_grind",
        "state_b": "cascade_fall",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 20,
        "description": "Trail persistence flowing between brief flashes and sustained golden cascades"
    }
}


def _generate_spark_oscillation(
    num_steps: int,
    num_cycles: float,
    pattern: str
) -> List[float]:
    """Generate oscillation alpha values [0, 1] for spark rhythmic presets."""
    values = []
    for i in range(num_steps):
        t = 2.0 * math.pi * num_cycles * i / num_steps

        if pattern == "sinusoidal":
            alpha = 0.5 * (1.0 + math.sin(t))
        elif pattern == "triangular":
            t_norm = (t / (2.0 * math.pi)) % 1.0
            alpha = 2.0 * t_norm if t_norm < 0.5 else 2.0 * (1.0 - t_norm)
        elif pattern == "square":
            t_norm = (t / (2.0 * math.pi)) % 1.0
            alpha = 0.0 if t_norm < 0.5 else 1.0
        else:
            alpha = 0.5 * (1.0 + math.sin(t))

        values.append(alpha)
    return values


def _get_spark_state_coords(state_id: str) -> Dict[str, float]:
    """Get normalized parameter coordinates for a canonical spark state."""
    state = SPARK_CANONICAL_STATES[state_id]
    return {p: state[p] for p in SPARK_PARAMETER_NAMES}


def _interpolate_spark_states(
    state_a: Dict[str, float],
    state_b: Dict[str, float],
    alpha: float
) -> Dict[str, float]:
    """Linear interpolation between two spark states."""
    return {
        p: state_a[p] * (1.0 - alpha) + state_b[p] * alpha
        for p in SPARK_PARAMETER_NAMES
    }


@mcp.tool()
def list_spark_rhythmic_presets() -> Dict[str, Any]:
    """
    List all available Phase 2.6 rhythmic presets for spark dynamics.

    Returns preset names, periods, patterns, state transitions, and descriptions.

    Cost: 0 tokens (dictionary access)
    """
    presets = {}
    for name, cfg in SPARK_RHYTHMIC_PRESETS.items():
        presets[name] = {
            "state_a": cfg["state_a"],
            "state_b": cfg["state_b"],
            "pattern": cfg["pattern"],
            "num_cycles": cfg["num_cycles"],
            "steps_per_cycle": cfg["steps_per_cycle"],
            "total_steps": cfg["num_cycles"] * cfg["steps_per_cycle"],
            "description": cfg["description"]
        }
    return {
        "domain": "spark_dynamics",
        "phase": "2.6",
        "preset_count": len(presets),
        "presets": presets,
        "available_periods": sorted(set(
            cfg["steps_per_cycle"] for cfg in SPARK_RHYTHMIC_PRESETS.values()
        )),
        "canonical_states": list(SPARK_CANONICAL_STATES.keys()),
        "parameter_names": SPARK_PARAMETER_NAMES
    }


@mcp.tool()
def generate_rhythmic_spark_sequence(
    state_a_id: str,
    state_b_id: str,
    oscillation_pattern: str = "sinusoidal",
    num_cycles: int = 3,
    steps_per_cycle: int = 20,
    phase_offset: float = 0.0
) -> Dict[str, Any]:
    """
    Generate rhythmic oscillation between two spark states.

    Phase 2.6 temporal composition for spark dynamics.
    Creates periodic transitions cycling between spark types.

    Args:
        state_a_id: Starting spark state (ember_drift, steel_wool_spin, etc.)
        state_b_id: Alternating spark state
        oscillation_pattern: "sinusoidal" | "triangular" | "square"
        num_cycles: Number of complete A→B→A cycles
        steps_per_cycle: Samples per cycle (this becomes the period)
        phase_offset: Starting phase (0.0 = A, 0.5 = B)

    Returns:
        Sequence with states, pattern info, and phase points

    Cost: 0 tokens (pure arithmetic)
    """
    if state_a_id not in SPARK_CANONICAL_STATES:
        return {"error": f"Unknown state: {state_a_id}",
                "available": list(SPARK_CANONICAL_STATES.keys())}
    if state_b_id not in SPARK_CANONICAL_STATES:
        return {"error": f"Unknown state: {state_b_id}",
                "available": list(SPARK_CANONICAL_STATES.keys())}

    total_steps = num_cycles * steps_per_cycle
    alphas = _generate_spark_oscillation(total_steps, num_cycles, oscillation_pattern)

    # Apply phase offset
    if phase_offset > 0:
        offset_steps = int(phase_offset * steps_per_cycle)
        alphas = alphas[offset_steps:] + alphas[:offset_steps]

    state_a = _get_spark_state_coords(state_a_id)
    state_b = _get_spark_state_coords(state_b_id)

    sequence = []
    for i, alpha in enumerate(alphas):
        state = _interpolate_spark_states(state_a, state_b, alpha)
        state["_step"] = i
        state["_alpha"] = round(alpha, 4)
        state["_phase"] = round((i % steps_per_cycle) / steps_per_cycle, 4)
        sequence.append(state)

    return {
        "domain": "spark_dynamics",
        "state_a": state_a_id,
        "state_b": state_b_id,
        "oscillation_pattern": oscillation_pattern,
        "num_cycles": num_cycles,
        "steps_per_cycle": steps_per_cycle,
        "total_steps": total_steps,
        "phase_offset": phase_offset,
        "parameter_names": SPARK_PARAMETER_NAMES,
        "sequence": sequence
    }


@mcp.tool()
def apply_spark_rhythmic_preset(preset_name: str) -> Dict[str, Any]:
    """
    Apply a curated spark rhythmic pattern preset.

    Phase 2.6 convenience tool with pre-configured patterns.

    Available presets:
    - energy_sweep: ember_drift ↔ welding_arc (period 18, thermal cycling)
    - density_pulse: steel_wool_spin ↔ pyro_fountain (period 22, density pulsing)
    - velocity_ramp: ember_drift ↔ aerial_burst (period 28, speed ramp)
    - scatter_cycle: industrial_grind ↔ aerial_burst (period 14, spread oscillation)
    - persistence_flow: industrial_grind ↔ cascade_fall (period 20, trail length)

    Cost: 0 tokens
    """
    if preset_name not in SPARK_RHYTHMIC_PRESETS:
        return {
            "error": f"Unknown preset: {preset_name}",
            "available": list(SPARK_RHYTHMIC_PRESETS.keys())
        }

    cfg = SPARK_RHYTHMIC_PRESETS[preset_name]
    return generate_rhythmic_spark_sequence(
        state_a_id=cfg["state_a"],
        state_b_id=cfg["state_b"],
        oscillation_pattern=cfg["pattern"],
        num_cycles=cfg["num_cycles"],
        steps_per_cycle=cfg["steps_per_cycle"]
    )


@mcp.tool()
def get_spark_canonical_states() -> Dict[str, Any]:
    """
    Get all canonical spark states with normalized parameter coordinates.

    These are the reference points in spark morphospace used by
    Phase 2.6 presets and Phase 2.7 visualization.

    Cost: 0 tokens (dictionary access)
    """
    states = {}
    for state_id, state_data in SPARK_CANONICAL_STATES.items():
        states[state_id] = {
            "coordinates": {p: state_data[p] for p in SPARK_PARAMETER_NAMES},
            "source_ref": state_data["_source_ref"],
            "description": state_data["_description"]
        }
    return {
        "domain": "spark_dynamics",
        "parameter_names": SPARK_PARAMETER_NAMES,
        "state_count": len(states),
        "states": states
    }


# ============================================================================
# PHASE 2.7: ATTRACTOR VISUALIZATION PROMPT GENERATION
# ============================================================================
# Visual vocabulary types mapping parameter coordinates to image-generation
# keywords. Each type represents a distinct visual archetype in spark
# morphospace, identified by nearest-neighbor matching.

SPARK_VISUAL_TYPES = {
    "ember_glow": {
        "coords": {
            "emission_energy": 0.15,
            "particle_velocity": 0.10,
            "spatial_spread": 0.30,
            "density_saturation": 0.10,
            "temporal_persistence": 0.55
        },
        "keywords": [
            "glowing embers rising on thermal updraft",
            "deep red-orange point particles",
            "sparse individual ember trails",
            "warm convection-driven drift",
            "soft luminous falloff against darkness",
            "meditative campfire atmosphere"
        ],
        "optical_properties": {
            "finish": "matte_glow",
            "dominant_wavelength": "deep_red_orange",
            "edge_quality": "very_soft_gradient",
            "luminosity": "low_warm"
        },
        "color_associations": [
            "deep cherry red", "amber orange", "dark umber shadows",
            "warm black negative space"
        ]
    },
    "steel_wool_orb": {
        "coords": {
            "emission_energy": 0.35,
            "particle_velocity": 0.45,
            "spatial_spread": 0.85,
            "density_saturation": 0.20,
            "temporal_persistence": 0.50
        },
        "keywords": [
            "radial steel wool spark sphere",
            "golden-orange ballistic arcs",
            "individual particle trail streaks",
            "long-exposure orbital light painting",
            "centrifugal spark trajectories",
            "photographic luminous sphere against night sky"
        ],
        "optical_properties": {
            "finish": "streak_trails",
            "dominant_wavelength": "golden_orange",
            "edge_quality": "trailing_falloff",
            "luminosity": "moderate_warm"
        },
        "color_associations": [
            "golden amber trails", "warm orange arcs",
            "fading yellow streaks", "deep black background"
        ]
    },
    "industrial_shower": {
        "coords": {
            "emission_energy": 0.55,
            "particle_velocity": 0.70,
            "spatial_spread": 0.40,
            "density_saturation": 0.90,
            "temporal_persistence": 0.10
        },
        "keywords": [
            "high-velocity directional spark shower",
            "saturated bright-orange particle stream",
            "sharp contact-point emission cone",
            "frozen-motion individual spark particles",
            "industrial metalwork cutting spray",
            "concentrated fan of incandescent fragments"
        ],
        "optical_properties": {
            "finish": "frozen_motion",
            "dominant_wavelength": "bright_orange_yellow",
            "edge_quality": "sharp_directional",
            "luminosity": "high_concentrated"
        },
        "color_associations": [
            "bright orange-yellow core", "white-hot contact point",
            "cooling orange tails", "steel-blue ambient"
        ]
    },
    "pyrotechnic_bloom": {
        "coords": {
            "emission_energy": 0.55,
            "particle_velocity": 0.50,
            "spatial_spread": 0.45,
            "density_saturation": 0.95,
            "temporal_persistence": 0.60
        },
        "keywords": [
            "pyrotechnic fountain vertical column",
            "saturated laminar spark core with turbulent edges",
            "yellow-white sustained emission plume",
            "dense upward particle spray",
            "vertical firework fountain eruption",
            "brilliant column against dark background"
        ],
        "optical_properties": {
            "finish": "saturated_plume",
            "dominant_wavelength": "yellow_white",
            "edge_quality": "laminar_core_turbulent_edge",
            "luminosity": "high_sustained"
        },
        "color_associations": [
            "brilliant yellow-white core", "orange-gold turbulent fringe",
            "white sparks at peak", "deep black surround"
        ]
    },
    "cascade_curtain": {
        "coords": {
            "emission_energy": 0.45,
            "particle_velocity": 0.25,
            "spatial_spread": 0.60,
            "density_saturation": 0.50,
            "temporal_persistence": 0.90
        },
        "keywords": [
            "gravity-dominant downward spark cascade",
            "long-persistence golden trailing stars",
            "willow-droop curtain of falling sparks",
            "sustained luminous shower descent",
            "waterfall of cooling golden particles",
            "drooping spark curtain with extended burn"
        ],
        "optical_properties": {
            "finish": "trailing_persistence",
            "dominant_wavelength": "warm_gold",
            "edge_quality": "soft_drooping_tails",
            "luminosity": "moderate_sustained"
        },
        "color_associations": [
            "warm gold drooping trails", "silver-white initial burst",
            "fading amber persistence", "graduated darkness"
        ]
    },
    "arc_intense": {
        "coords": {
            "emission_energy": 0.95,
            "particle_velocity": 0.30,
            "spatial_spread": 0.15,
            "density_saturation": 0.70,
            "temporal_persistence": 0.05
        },
        "keywords": [
            "intense white-hot welding arc point source",
            "brilliant concentrated spatter pattern",
            "extreme-temperature molten metal droplets",
            "blinding arc light with UV halo",
            "tight radial spatter from weld pool",
            "maximum luminosity concentrated emission"
        ],
        "optical_properties": {
            "finish": "blinding_point",
            "dominant_wavelength": "brilliant_white",
            "edge_quality": "sharp_halo",
            "luminosity": "extreme_concentrated"
        },
        "color_associations": [
            "blinding white-blue arc", "white-hot spatter droplets",
            "violet UV fringe", "deep shadow contrast"
        ]
    }
}


def _spark_param_distance(
    state: Dict[str, float],
    target: Dict[str, float]
) -> float:
    """Euclidean distance between two states in spark parameter space."""
    total = 0.0
    for p in SPARK_PARAMETER_NAMES:
        diff = state.get(p, 0.5) - target.get(p, 0.5)
        total += diff * diff
    return math.sqrt(total)


def _find_nearest_spark_visual_type(
    state: Dict[str, float]
) -> Tuple[str, float, Dict[str, Any]]:
    """Find the nearest visual type to a given parameter state."""
    best_name = None
    best_dist = float("inf")
    best_data = None

    for type_name, type_data in SPARK_VISUAL_TYPES.items():
        dist = _spark_param_distance(state, type_data["coords"])
        if dist < best_dist:
            best_dist = dist
            best_name = type_name
            best_data = type_data

    return best_name, best_dist, best_data


@mcp.tool()
def extract_spark_visual_vocabulary(
    state: Dict[str, float],
    strength: float = 1.0
) -> Dict[str, Any]:
    """
    Extract visual vocabulary from spark parameter coordinates.

    Phase 2.7 tool: Maps a 5D parameter state to the nearest canonical
    spark visual type and returns image-generation-ready keywords.

    Uses nearest-neighbor matching against 6 visual types derived from
    the spark dynamics taxonomy.

    Args:
        state: Parameter coordinates dict with keys:
            emission_energy, particle_velocity, spatial_spread,
            density_saturation, temporal_persistence
        strength: Keyword weight multiplier [0.0, 1.0] (default: 1.0)

    Returns:
        Dict with nearest_type, distance, keywords,
        optical_properties, color_associations

    Cost: 0 tokens (pure Layer 2 computation)
    """
    nearest_name, distance, nearest_data = _find_nearest_spark_visual_type(state)

    # Apply strength filtering — at low strength, return fewer keywords
    n_keywords = max(2, int(len(nearest_data["keywords"]) * strength))
    keywords = nearest_data["keywords"][:n_keywords]

    return {
        "nearest_type": nearest_name,
        "distance": round(distance, 4),
        "keywords": keywords,
        "optical_properties": nearest_data["optical_properties"],
        "color_associations": nearest_data["color_associations"],
        "parameter_names": SPARK_PARAMETER_NAMES,
        "input_state": {p: state.get(p, 0.5) for p in SPARK_PARAMETER_NAMES}
    }


@mcp.tool()
def generate_spark_attractor_prompt(
    attractor_state: Optional[Dict[str, float]] = None,
    preset_name: Optional[str] = None,
    mode: str = "composite",
    style_modifier: str = "",
    keyframe_count: int = 4
) -> Dict[str, Any]:
    """
    Generate image prompt from spark attractor state or rhythmic preset.

    Phase 2.7 tool: Translates mathematical parameter coordinates into
    visual prompts suitable for image generation (ComfyUI, Stable Diffusion,
    DALL-E, etc.).

    Modes:
        composite: Single blended prompt from attractor state
        sequence: Multiple keyframe prompts from rhythmic preset trajectory

    Args:
        attractor_state: Parameter coordinates dict (for composite mode).
            If None, uses preset_name to generate from a preset.
        preset_name: Rhythmic preset name (for sequence mode, or as
            source for composite if attractor_state is None).
        mode: "composite" | "sequence"
        style_modifier: Optional prefix ("photorealistic", "oil painting", etc.)
        keyframe_count: Number of keyframes for sequence mode (default: 4)

    Returns:
        Dict with prompt(s), vocabulary details, and source metadata

    Cost: 0 tokens (Layer 2 deterministic)
    """
    if mode == "composite":
        # Single blended prompt from a state
        if attractor_state is None:
            if preset_name and preset_name in SPARK_RHYTHMIC_PRESETS:
                # Use midpoint of preset as representative state
                cfg = SPARK_RHYTHMIC_PRESETS[preset_name]
                sa = _get_spark_state_coords(cfg["state_a"])
                sb = _get_spark_state_coords(cfg["state_b"])
                attractor_state = _interpolate_spark_states(sa, sb, 0.5)
            else:
                # Default to steel wool orb
                attractor_state = _get_spark_state_coords("steel_wool_spin")

        vocab = _find_nearest_spark_visual_type(attractor_state)
        nearest_name, distance, nearest_data = vocab

        keywords = nearest_data["keywords"]
        colors = nearest_data["color_associations"]

        prompt_parts = []
        if style_modifier:
            prompt_parts.append(style_modifier)
        prompt_parts.extend(keywords)
        prompt_parts.extend(colors[:2])

        return {
            "mode": "composite",
            "prompt": ", ".join(prompt_parts),
            "vocabulary": {
                "nearest_type": nearest_name,
                "distance": round(distance, 4),
                "keywords": keywords,
                "optical_properties": nearest_data["optical_properties"],
                "color_associations": colors
            },
            "source": {
                "preset_name": preset_name,
                "state": {p: round(attractor_state.get(p, 0.5), 4)
                          for p in SPARK_PARAMETER_NAMES}
            }
        }

    elif mode == "sequence":
        # Multiple keyframe prompts from preset trajectory
        if not preset_name or preset_name not in SPARK_RHYTHMIC_PRESETS:
            return {
                "error": "sequence mode requires a valid preset_name",
                "available": list(SPARK_RHYTHMIC_PRESETS.keys())
            }

        cfg = SPARK_RHYTHMIC_PRESETS[preset_name]
        total_steps = cfg["num_cycles"] * cfg["steps_per_cycle"]
        alphas = _generate_spark_oscillation(
            total_steps, cfg["num_cycles"], cfg["pattern"]
        )
        sa = _get_spark_state_coords(cfg["state_a"])
        sb = _get_spark_state_coords(cfg["state_b"])

        # Extract evenly spaced keyframes
        step_indices = [
            int(i * (total_steps - 1) / (keyframe_count - 1))
            for i in range(keyframe_count)
        ]

        keyframes = []
        for idx in step_indices:
            alpha = alphas[idx]
            state = _interpolate_spark_states(sa, sb, alpha)
            nearest_name, distance, nearest_data = _find_nearest_spark_visual_type(state)

            kw = nearest_data["keywords"]
            colors = nearest_data["color_associations"]

            prompt_parts = []
            if style_modifier:
                prompt_parts.append(style_modifier)
            prompt_parts.extend(kw)
            prompt_parts.extend(colors[:2])

            keyframes.append({
                "step": idx,
                "alpha": round(alpha, 4),
                "prompt": ", ".join(prompt_parts),
                "nearest_type": nearest_name,
                "distance": round(distance, 4),
                "state": {p: round(state.get(p, 0.5), 4)
                          for p in SPARK_PARAMETER_NAMES}
            })

        return {
            "mode": "sequence",
            "preset": preset_name,
            "description": cfg["description"],
            "keyframe_count": keyframe_count,
            "total_steps": total_steps,
            "period": cfg["steps_per_cycle"],
            "keyframes": keyframes
        }

    else:
        return {"error": f"Unknown mode: {mode}", "available": ["composite", "sequence"]}


@mcp.tool()
def list_spark_visual_types() -> Dict[str, Any]:
    """
    List all spark visual vocabulary types for Phase 2.7 prompt generation.

    Returns the 6 canonical visual archetypes with their parameter coordinates,
    keywords, optical properties, and color associations.

    Cost: 0 tokens (dictionary access)
    """
    types = {}
    for type_name, type_data in SPARK_VISUAL_TYPES.items():
        types[type_name] = {
            "coords": type_data["coords"],
            "keyword_count": len(type_data["keywords"]),
            "keywords_preview": type_data["keywords"][:3],
            "optical_finish": type_data["optical_properties"]["finish"],
            "dominant_color": type_data["optical_properties"]["dominant_wavelength"]
        }
    return {
        "domain": "spark_dynamics",
        "phase": "2.7",
        "visual_type_count": len(types),
        "types": types,
        "usage": "Use extract_spark_visual_vocabulary(state) to map coordinates to keywords"
    }


# ============================================================================
# UPDATED DOMAIN INFORMATION (Phase 2.6 + 2.7)
# ============================================================================

@mcp.tool()
def get_spark_dynamics_info() -> Dict[str, Any]:
    """
    Get comprehensive information about the Spark Dynamics domain.

    Returns taxonomy statistics, available sources, patterns, and
    composition guidance for integration with other domains.

    Cost: 0 tokens (dictionary access)
    """
    return {
        "domain": "Spark Dynamics",
        "version": "2.0.0",
        "description": "Deterministic visual vocabulary for spark, ember, and particle combustion dynamics",
        "architecture": "3-layer cost optimization (0 tokens total)",
        "phase_2_6_enhancements": {
            "rhythmic_composition": True,
            "preset_count": len(SPARK_RHYTHMIC_PRESETS),
            "available_presets": list(SPARK_RHYTHMIC_PRESETS.keys()),
            "available_periods": sorted(set(
                cfg["steps_per_cycle"] for cfg in SPARK_RHYTHMIC_PRESETS.values()
            )),
            "canonical_state_count": len(SPARK_CANONICAL_STATES),
            "canonical_states": list(SPARK_CANONICAL_STATES.keys()),
            "parameter_names": SPARK_PARAMETER_NAMES
        },
        "phase_2_7_enhancements": {
            "attractor_visualization": True,
            "visual_type_count": len(SPARK_VISUAL_TYPES),
            "visual_types": list(SPARK_VISUAL_TYPES.keys()),
            "prompt_modes": ["composite", "sequence"],
            "supported_generators": ["ComfyUI", "Stable Diffusion", "DALL-E", "Midjourney"]
        },
        "statistics": {
            "spark_sources": len(SPARK_SOURCES),
            "flow_patterns": len(FLOW_PATTERNS),
            "trajectory_types": len(TRAJECTORY_TYPES),
            "density_classes": len(DENSITY_CLASSES),
            "temporal_phases": len(TEMPORAL_PHASES)
        },
        "source_categories": {
            "pyrotechnic": [k for k, v in SPARK_SOURCES.items() if v["category"] == "pyrotechnic"],
            "industrial": [k for k, v in SPARK_SOURCES.items() if v["category"] == "industrial"],
            "natural": [k for k, v in SPARK_SOURCES.items() if v["category"] == "natural"]
        },
        "pattern_categories": {
            "pyrotechnic": [k for k, v in FLOW_PATTERNS.items() if v["category"] == "pyrotechnic"],
            "steel_wool": [k for k, v in FLOW_PATTERNS.items() if v["category"] == "steel_wool"],
            "industrial": [k for k, v in FLOW_PATTERNS.items() if v["category"] == "industrial"]
        },
        "composition_partners": [
            "microscopy-aesthetics (structural overlay)",
            "nuclear-aesthetic (energy scale bridging)",
            "catastrophe-morph (phase transition mapping)",
            "diatom-morph (particle structure detail)",
            "heraldic-blazonry (ceremonial fire symbolism)"
        ],
        "domain_registry_integration": {
            "domain_id": "spark_dynamics",
            "parameter_names": SPARK_PARAMETER_NAMES,
            "preset_periods": sorted(set(
                cfg["steps_per_cycle"] for cfg in SPARK_RHYTHMIC_PRESETS.values()
            )),
            "period_interactions": {
                "shared_with_nuclear": [18],
                "shared_with_microscopy": [20],
                "shared_with_catastrophe": [20, 22],
                "shared_with_diatom": [18, 20],
                "shared_with_heraldic": [22],
                "unique_to_spark": [14, 28],
                "composite_beat_match": 28
            }
        },
        "temperature_ranges": {
            "campfire_ember": "1073K (deep red)",
            "steel_wool": "973-1800K (orange-golden)",
            "pyrotechnic": "1800-2200K (yellow-white)",
            "welding": "3073K (brilliant white)",
            "thermite": "2773K (white-hot)"
        }
    }


if __name__ == "__main__":
    mcp.run()
