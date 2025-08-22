"""
Georgia Legal Authority Structure
Defines Georgia court hierarchy and legal authority framework
"""

from enum import Enum
from dataclasses import dataclass
from typing import Dict, List, Optional, Any
import json
import logging

logger = logging.getLogger(__name__)

class CourtLevel(Enum):
    """Georgia court hierarchy levels"""
    SUPREME_COURT = "Supreme Court"
    COURT_OF_APPEALS = "Court of Appeals"
    SUPERIOR_COURT = "Superior Court"
    STATE_COURT = "State Court"
    MAGISTRATE_COURT = "Magistrate Court"
    PROBATE_COURT = "Probate Court"
    JUVENILE_COURT = "Juvenile Court"
    MUNICIPAL_COURT = "Municipal Court"

class CircuitType(Enum):
    """Georgia judicial circuit types"""
    SUPERIOR_COURT_CIRCUIT = "Superior Court Circuit"
    STATE_COURT_CIRCUIT = "State Court Circuit"
    JUVENILE_COURT_CIRCUIT = "Juvenile Court Circuit"

@dataclass
class CourtCircuit:
    """Represents a Georgia judicial circuit"""
    circuit_number: int
    circuit_name: str
    circuit_type: CircuitType
    counties: List[str]
    judges: List[str]
    courthouse_addresses: Dict[str, str]
    local_rules: Dict[str, Any]
    filing_requirements: Dict[str, Any]

@dataclass
class CourtAuthority:
    """Represents court authority and jurisdiction"""
    court_level: CourtLevel
    jurisdiction: str
    authority_scope: List[str]
    appellate_path: Optional[str]
    specializations: List[str]

class GeorgiaLegalAuthority:
    """
    Comprehensive Georgia legal authority structure and court hierarchy
    """
    
    def __init__(self):
        self.court_hierarchy = self._initialize_court_hierarchy()
        self.circuits = self._initialize_circuits()
        self.authority_mapping = self._initialize_authority_mapping()
        
    def _initialize_court_hierarchy(self) -> Dict[CourtLevel, CourtAuthority]:
        """Initialize Georgia court hierarchy"""
        return {
            CourtLevel.SUPREME_COURT: CourtAuthority(
                court_level=CourtLevel.SUPREME_COURT,
                jurisdiction="Statewide",
                authority_scope=[
                    "Constitutional questions",
                    "Title to land",
                    "Equity cases",
                    "Cases involving wills",
                    "Habeas corpus",
                    "Extraordinary remedies",
                    "Cases certified by Court of Appeals"
                ],
                appellate_path=None,
                specializations=["Constitutional law", "Appellate practice"]
            ),
            CourtLevel.COURT_OF_APPEALS: CourtAuthority(
                court_level=CourtLevel.COURT_OF_APPEALS,
                jurisdiction="Statewide",
                authority_scope=[
                    "Appeals from Superior Courts",
                    "Appeals from State Courts",
                    "Appeals from Juvenile Courts",
                    "Appeals from Probate Courts"
                ],
                appellate_path="Supreme Court",
                specializations=["Appellate practice", "Civil procedure"]
            ),
            CourtLevel.SUPERIOR_COURT: CourtAuthority(
                court_level=CourtLevel.SUPERIOR_COURT,
                jurisdiction="Circuit-based",
                authority_scope=[
                    "Felony criminal cases",
                    "Civil cases over $25,000",
                    "Equity cases",
                    "Domestic relations",
                    "Real estate disputes",
                    "Probate matters"
                ],
                appellate_path="Court of Appeals",
                specializations=["Criminal law", "Civil litigation", "Family law"]
            ),
            CourtLevel.STATE_COURT: CourtAuthority(
                court_level=CourtLevel.STATE_COURT,
                jurisdiction="County-based",
                authority_scope=[
                    "Misdemeanor criminal cases",
                    "Civil cases under $25,000",
                    "Traffic violations",
                    "Small claims"
                ],
                appellate_path="Superior Court",
                specializations=["Criminal law", "Civil procedure", "Traffic law"]
            ),
            CourtLevel.MAGISTRATE_COURT: CourtAuthority(
                court_level=CourtLevel.MAGISTRATE_COURT,
                jurisdiction="County-based",
                authority_scope=[
                    "Small claims under $15,000",
                    "Warrants",
                    "Preliminary hearings",
                    "Bail hearings"
                ],
                appellate_path="Superior Court",
                specializations=["Small claims", "Criminal procedure"]
            ),
            CourtLevel.PROBATE_COURT: CourtAuthority(
                court_level=CourtLevel.PROBATE_COURT,
                jurisdiction="County-based",
                authority_scope=[
                    "Wills and estates",
                    "Guardianships",
                    "Conservatorships",
                    "Marriage licenses",
                    "Firearms licenses"
                ],
                appellate_path="Superior Court",
                specializations=["Probate law", "Estate planning"]
            ),
            CourtLevel.JUVENILE_COURT: CourtAuthority(
                court_level=CourtLevel.JUVENILE_COURT,
                jurisdiction="County-based",
                authority_scope=[
                    "Delinquency cases",
                    "Dependency cases",
                    "Traffic violations by minors",
                    "Child support"
                ],
                appellate_path="Superior Court",
                specializations=["Juvenile law", "Family law"]
            ),
            CourtLevel.MUNICIPAL_COURT: CourtAuthority(
                court_level=CourtLevel.MUNICIPAL_COURT,
                jurisdiction="Municipality-based",
                authority_scope=[
                    "Ordinance violations",
                    "Traffic violations",
                    "Code enforcement"
                ],
                appellate_path="State Court",
                specializations=["Municipal law", "Traffic law"]
            )
        }
    
    def _initialize_circuits(self) -> Dict[int, CourtCircuit]:
        """Initialize Georgia judicial circuits"""
        # This would be populated with actual circuit data
        return {
            1: CourtCircuit(
                circuit_number=1,
                circuit_name="Atlantic Judicial Circuit",
                circuit_type=CircuitType.SUPERIOR_COURT_CIRCUIT,
                counties=["Bryan", "Chatham", "Effingham"],
                judges=["Judge John E. Morse Jr.", "Judge Louisa Abbot"],
                courthouse_addresses={
                    "Bryan": "100 Court Street, Pembroke, GA 31321",
                    "Chatham": "133 Montgomery Street, Savannah, GA 31401",
                    "Effingham": "601 North Laurel Street, Springfield, GA 31329"
                },
                local_rules={
                    "filing_requirements": "Electronic filing required",
                    "motion_practice": "Motions must be filed 10 days before hearing",
                    "discovery": "Initial disclosures due within 30 days"
                },
                filing_requirements={
                    "electronic_filing": True,
                    "filing_fees": {"civil": 210.00, "criminal": 50.00},
                    "service_requirements": "Personal service or certified mail"
                }
            )
            # Additional circuits would be added here
        }
    
    def _initialize_authority_mapping(self) -> Dict[str, CourtLevel]:
        """Initialize authority mapping for different case types"""
        return {
            "felony_criminal": CourtLevel.SUPERIOR_COURT,
            "misdemeanor_criminal": CourtLevel.STATE_COURT,
            "civil_over_25000": CourtLevel.SUPERIOR_COURT,
            "civil_under_25000": CourtLevel.STATE_COURT,
            "small_claims": CourtLevel.MAGISTRATE_COURT,
            "probate": CourtLevel.PROBATE_COURT,
            "juvenile": CourtLevel.JUVENILE_COURT,
            "municipal": CourtLevel.MUNICIPAL_COURT,
            "constitutional": CourtLevel.SUPREME_COURT,
            "appellate": CourtLevel.COURT_OF_APPEALS
        }
    
    def get_court_authority(self, court_level: CourtLevel) -> CourtAuthority:
        """Get authority information for a specific court level"""
        return self.court_hierarchy.get(court_level)
    
    def get_appropriate_court(self, case_type: str, case_value: Optional[float] = None) -> CourtLevel:
        """Determine the appropriate court for a case type"""
        if case_type in self.authority_mapping:
            court_level = self.authority_mapping[case_type]
            
            # Handle civil cases with value considerations
            if case_type == "civil" and case_value:
                if case_value > 25000:
                    return CourtLevel.SUPERIOR_COURT
                elif case_value > 15000:
                    return CourtLevel.STATE_COURT
                else:
                    return CourtLevel.MAGISTRATE_COURT
            
            return court_level
        
        raise ValueError(f"Unknown case type: {case_type}")
    
    def get_circuit_info(self, circuit_number: int) -> Optional[CourtCircuit]:
        """Get information about a specific circuit"""
        return self.circuits.get(circuit_number)
    
    def get_appellate_path(self, court_level: CourtLevel) -> Optional[str]:
        """Get the appellate path for a court level"""
        authority = self.get_court_authority(court_level)
        return authority.appellate_path if authority else None
    
    def get_court_specializations(self, court_level: CourtLevel) -> List[str]:
        """Get specializations for a court level"""
        authority = self.get_court_authority(court_level)
        return authority.specializations if authority else []
    
    def validate_jurisdiction(self, court_level: CourtLevel, case_type: str) -> bool:
        """Validate if a court has jurisdiction over a case type"""
        authority = self.get_court_authority(court_level)
        if not authority:
            return False
        
        # Check if case type falls within authority scope
        case_type_mapping = {
            "felony": "Felony criminal cases",
            "misdemeanor": "Misdemeanor criminal cases",
            "civil": "Civil cases",
            "equity": "Equity cases",
            "probate": "Probate matters",
            "juvenile": "Delinquency cases"
        }
        
        mapped_scope = case_type_mapping.get(case_type)
        return mapped_scope in authority.authority_scope if mapped_scope else False
    
    def get_circuit_by_county(self, county: str) -> Optional[CourtCircuit]:
        """Find circuit by county name"""
        for circuit in self.circuits.values():
            if county in circuit.counties:
                return circuit
        return None
    
    def get_all_circuits(self) -> List[CourtCircuit]:
        """Get all circuits"""
        return list(self.circuits.values())
    
    def get_court_hierarchy_summary(self) -> Dict[str, Any]:
        """Get a summary of the court hierarchy"""
        return {
            "hierarchy": {
                level.value: {
                    "jurisdiction": auth.jurisdiction,
                    "authority_scope": auth.authority_scope,
                    "appellate_path": auth.appellate_path,
                    "specializations": auth.specializations
                }
                for level, auth in self.court_hierarchy.items()
            },
            "total_circuits": len(self.circuits),
            "circuit_types": [circuit_type.value for circuit_type in CircuitType]
        }
    
    async def establish_georgia_legal_hierarchy(self) -> Dict[str, Any]:
        """Establish and validate Georgia legal hierarchy"""
        try:
            logger.info("Establishing Georgia legal hierarchy")
            
            # Validate court hierarchy
            hierarchy_validation = self._validate_court_hierarchy()
            
            # Validate circuit structure
            circuit_validation = self._validate_circuit_structure()
            
            # Validate authority mapping
            authority_validation = self._validate_authority_mapping()
            
            # Generate hierarchy summary
            hierarchy_summary = self._generate_hierarchy_summary()
            
            return {
                'status': 'success',
                'message': 'Georgia legal hierarchy established successfully',
                'hierarchy_validation': hierarchy_validation,
                'circuit_validation': circuit_validation,
                'authority_validation': authority_validation,
                'hierarchy_summary': hierarchy_summary,
                'total_courts': len(self.court_hierarchy),
                'total_circuits': len(self.circuits),
                'hierarchy_established': True
            }
            
        except Exception as e:
            logger.error(f"Failed to establish Georgia legal hierarchy: {str(e)}")
            return {
                'status': 'error',
                'message': f'Hierarchy establishment failed: {str(e)}'
            }
    
    def _validate_court_hierarchy(self) -> Dict[str, Any]:
        """Validate the court hierarchy structure"""
        validation_results = {
            'valid': True,
            'issues': [],
            'court_levels_validated': []
        }
        
        # Check that all required court levels are present
        required_levels = [
            CourtLevel.SUPREME_COURT,
            CourtLevel.COURT_OF_APPEALS,
            CourtLevel.SUPERIOR_COURT,
            CourtLevel.STATE_COURT,
            CourtLevel.MAGISTRATE_COURT,
            CourtLevel.PROBATE_COURT,
            CourtLevel.JUVENILE_COURT
        ]
        
        for level in required_levels:
            if level in self.court_hierarchy:
                validation_results['court_levels_validated'].append(level.value)
            else:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Missing court level: {level.value}')
        
        # Validate appellate paths
        for level, authority in self.court_hierarchy.items():
            if level != CourtLevel.SUPREME_COURT and not authority.appellate_path:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Missing appellate path for {level.value}')
        
        return validation_results
    
    def _validate_circuit_structure(self) -> Dict[str, Any]:
        """Validate the circuit structure"""
        validation_results = {
            'valid': True,
            'issues': [],
            'circuits_validated': []
        }
        
        # Check that circuits are properly structured
        for circuit_number, circuit in self.circuits.items():
            if circuit.circuit_number == circuit_number:
                validation_results['circuits_validated'].append(circuit_number)
            else:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Circuit number mismatch: {circuit_number}')
            
            # Check that circuit has counties
            if not circuit.counties:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Circuit {circuit_number} has no counties')
        
        return validation_results
    
    def _validate_authority_mapping(self) -> Dict[str, Any]:
        """Validate the authority mapping"""
        validation_results = {
            'valid': True,
            'issues': [],
            'mappings_validated': []
        }
        
        # Check that authority mappings are consistent
        for case_type, court_level in self.authority_mapping.items():
            if court_level in self.court_hierarchy:
                validation_results['mappings_validated'].append(case_type)
            else:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Invalid court level for {case_type}: {court_level.value}')
        
        return validation_results
    
    def _generate_hierarchy_summary(self) -> Dict[str, Any]:
        """Generate comprehensive hierarchy summary"""
        return {
            'court_hierarchy': {
                level.value: {
                    'jurisdiction': authority.jurisdiction,
                    'authority_scope': authority.authority_scope,
                    'appellate_path': authority.appellate_path,
                    'specializations': authority.specializations
                }
                for level, authority in self.court_hierarchy.items()
            },
            'circuit_summary': {
                'total_circuits': len(self.circuits),
                'circuit_types': list(set(circuit.circuit_type.value for circuit in self.circuits.values())),
                'counties_covered': sum(len(circuit.counties) for circuit in self.circuits.values())
            },
            'authority_summary': {
                'total_mappings': len(self.authority_mapping),
                'case_types': list(self.authority_mapping.keys())
            }
        }
    
    async def map_superior_court_circuits(self) -> Dict[str, Any]:
        """Map Georgia Superior Court circuits"""
        try:
            logger.info("Mapping Georgia Superior Court circuits")
            
            # Get all superior court circuits
            superior_circuits = {
                circuit_number: circuit for circuit_number, circuit in self.circuits.items()
                if circuit.circuit_type == CircuitType.SUPERIOR_COURT_CIRCUIT
            }
            
            # Validate circuit mapping
            mapping_validation = self._validate_circuit_mapping(superior_circuits)
            
            # Generate circuit summary
            circuit_summary = self._generate_circuit_summary(superior_circuits)
            
            return {
                'status': 'success',
                'message': 'Georgia Superior Court circuits mapped successfully',
                'total_circuits': len(superior_circuits),
                'circuit_mapping': superior_circuits,
                'mapping_validation': mapping_validation,
                'circuit_summary': circuit_summary
            }
            
        except Exception as e:
            logger.error(f"Failed to map superior court circuits: {str(e)}")
            return {
                'status': 'error',
                'message': f'Circuit mapping failed: {str(e)}'
            }
    
    def _validate_circuit_mapping(self, circuits: Dict[int, CourtCircuit]) -> Dict[str, Any]:
        """Validate the circuit mapping"""
        validation_results = {
            'valid': True,
            'issues': [],
            'circuits_validated': []
        }
        
        for circuit_number, circuit in circuits.items():
            if circuit.circuit_number == circuit_number:
                validation_results['circuits_validated'].append(circuit_number)
            else:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Circuit number mismatch: {circuit_number}')
            
            # Check that circuit has counties
            if not circuit.counties:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Circuit {circuit_number} has no counties')
            
            # Check that circuit has judges
            if not circuit.judges:
                validation_results['valid'] = False
                validation_results['issues'].append(f'Circuit {circuit_number} has no judges')
        
        return validation_results
    
    def _generate_circuit_summary(self, circuits: Dict[int, CourtCircuit]) -> Dict[str, Any]:
        """Generate summary of circuit mapping"""
        total_counties = sum(len(circuit.counties) for circuit in circuits.values())
        total_judges = sum(len(circuit.judges) for circuit in circuits.values())
        
        return {
            'total_circuits': len(circuits),
            'total_counties': total_counties,
            'total_judges': total_judges,
            'average_counties_per_circuit': total_counties / len(circuits) if circuits else 0,
            'average_judges_per_circuit': total_judges / len(circuits) if circuits else 0,
            'circuit_numbers': list(circuits.keys())
        } 