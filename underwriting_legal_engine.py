"""
Underwriting Legal Engine - SuperLawyer AI System
Analyzes legal factors affecting underwriting decisions
"""

import asyncio
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass
from enum import Enum


class UnderwritingRiskType(Enum):
    LITIGATION = "litigation"
    REGULATORY = "regulatory"
    COLLATERAL = "collateral"
    GUARANTY = "guaranty"
    CROSS_DEFAULT = "cross_default"


@dataclass
class UnderwritingAnalysis:
    legal_risk_score: float
    risk_factors: Dict[str, Any]
    compliance_issues: List[str]
    mitigation_strategies: List[str]
    approval_recommendation: str


class UnderwritingLegalEngine:
    """Comprehensive underwriting legal analysis engine"""
    
    def __init__(self):
        self.underwriting_standards = self._load_underwriting_guidelines()
        self.regulatory_requirements = self._load_lending_regulations()
        self.fair_lending_analyzer = FairLendingAnalyzer()
        self.collateral_analyzer = CollateralAnalyzer()
        self.guaranty_analyzer = GuarantyAnalyzer()
    
    def _load_underwriting_guidelines(self) -> Dict[str, Any]:
        """Load underwriting guidelines and standards"""
        return {
            'credit_analysis': {
                'five_cs': {
                    'character': 'borrower_reputation_and_history',
                    'capacity': 'ability_to_repay',
                    'capital': 'financial_resources',
                    'collateral': 'security_for_loan',
                    'conditions': 'economic_and_industry_factors'
                },
                'credit_scoring': {
                    'fico_score': 'credit_score_analysis',
                    'payment_history': 'payment_pattern_analysis',
                    'credit_utilization': 'debt_to_income_analysis',
                    'credit_mix': 'diversification_of_credit'
                }
            },
            'legal_risk_assessment': {
                'litigation_exposure': 'pending_and_threatened_litigation',
                'regulatory_compliance': 'regulatory_standing_and_history',
                'contract_enforceability': 'legal_obligation_analysis',
                'intellectual_property': 'ip_ownership_and_protection',
                'environmental_liability': 'environmental_risk_assessment'
            },
            'collateral_analysis': {
                'perfection_requirements': 'security_interest_perfection',
                'priority_analysis': 'lien_priority_determination',
                'valuation_standards': 'collateral_valuation_methods',
                'insurance_requirements': 'collateral_insurance_coverage'
            }
        }
    
    def _load_lending_regulations(self) -> Dict[str, Any]:
        """Load lending regulatory requirements"""
        return {
            'fair_lending_laws': {
                'equal_credit_opportunity_act': 'prohibition_of_discrimination',
                'fair_housing_act': 'housing_discrimination_prohibition',
                'community_reinvestment_act': 'community_lending_requirements',
                'home_mortgage_disclosure_act': 'mortgage_lending_data_collection'
            },
            'consumer_protection': {
                'truth_in_lending_act': 'credit_disclosure_requirements',
                'real_estate_settlement_procedures_act': 'settlement_disclosure_requirements',
                'fair_credit_reporting_act': 'credit_reporting_requirements',
                'fair_debt_collection_practices_act': 'debt_collection_requirements'
            },
            'usury_laws': {
                'federal_usury': 'federal_interest_rate_limits',
                'state_usury': 'state_specific_interest_limits',
                'preemption_analysis': 'federal_preemption_of_state_laws'
            },
            'banking_regulations': {
                'lending_limits': 'national_bank_lending_limits',
                'capital_requirements': 'risk_based_capital_requirements',
                'loan_loss_reserves': 'allowance_for_loan_losses'
            }
        }
    
    async def analyze_credit_risk_legal_factors(self, borrower_profile: Dict[str, Any], loan_terms: Dict[str, Any]) -> UnderwritingAnalysis:
        """Analyze legal factors affecting underwriting decisions"""
        legal_risk_factors = {
            'litigation_exposure': await self._assess_litigation_risk(borrower_profile),
            'regulatory_compliance': await self._evaluate_regulatory_standing(borrower_profile),
            'collateral_enforceability': await self._analyze_security_interests(loan_terms),
            'guaranty_enforceability': await self._evaluate_guarantees(loan_terms),
            'cross_default_provisions': await self._analyze_cross_defaults(loan_terms)
        }
        
        legal_risk_score = self._calculate_legal_risk_score(legal_risk_factors)
        compliance_issues = await self._identify_compliance_issues(borrower_profile, loan_terms)
        mitigation_strategies = self._generate_mitigation_strategies(legal_risk_factors, compliance_issues)
        approval_recommendation = self._generate_approval_recommendation(legal_risk_score, compliance_issues)
        
        return UnderwritingAnalysis(
            legal_risk_score=legal_risk_score,
            risk_factors=legal_risk_factors,
            compliance_issues=compliance_issues,
            mitigation_strategies=mitigation_strategies,
            approval_recommendation=approval_recommendation
        )
    
    async def _assess_litigation_risk(self, borrower_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Assess litigation exposure and risk"""
        pending_litigation = borrower_profile.get('pending_litigation', [])
        threatened_claims = borrower_profile.get('threatened_claims', [])
        litigation_history = borrower_profile.get('litigation_history', [])
        
        total_exposure = 0
        high_risk_litigation = []
        
        # Analyze pending litigation
        for case in pending_litigation:
            exposure = case.get('potential_exposure', 0)
            total_exposure += exposure
            
            if case.get('risk_level', 'low') in ['high', 'very_high']:
                high_risk_litigation.append(case)
        
        # Assess risk level
        if total_exposure > 1000000 or len(high_risk_litigation) > 2:
            risk_level = 'high'
        elif total_exposure > 500000 or len(high_risk_litigation) > 0:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'risk_level': risk_level,
            'total_exposure': total_exposure,
            'high_risk_cases': high_risk_litigation,
            'litigation_count': len(pending_litigation) + len(threatened_claims),
            'recommendations': self._generate_litigation_recommendations(risk_level, total_exposure)
        }
    
    async def _evaluate_regulatory_standing(self, borrower_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Evaluate regulatory compliance and standing"""
        regulatory_history = borrower_profile.get('regulatory_history', [])
        compliance_status = borrower_profile.get('compliance_status', {})
        industry_regulations = borrower_profile.get('industry_regulations', [])
        
        violations = []
        warnings = []
        
        # Check for regulatory violations
        for violation in regulatory_history:
            if violation.get('severity', 'low') in ['high', 'critical']:
                violations.append(violation)
            else:
                warnings.append(violation)
        
        # Assess compliance status
        if len(violations) > 0:
            risk_level = 'high'
        elif len(warnings) > 2:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'risk_level': risk_level,
            'violations': violations,
            'warnings': warnings,
            'compliance_score': self._calculate_compliance_score(compliance_status),
            'recommendations': self._generate_regulatory_recommendations(risk_level, violations)
        }
    
    async def _analyze_security_interests(self, loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze security interest enforceability"""
        collateral = loan_terms.get('collateral', {})
        security_agreement = loan_terms.get('security_agreement', {})
        
        perfection_issues = []
        priority_concerns = []
        
        # Check perfection requirements
        for asset_type, asset_info in collateral.items():
            if not asset_info.get('perfected', False):
                perfection_issues.append(f"{asset_type}_not_perfected")
            
            if asset_info.get('priority_risk', False):
                priority_concerns.append(f"{asset_type}_priority_risk")
        
        # Assess enforceability
        if len(perfection_issues) > 0:
            risk_level = 'high'
        elif len(priority_concerns) > 0:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'risk_level': risk_level,
            'perfection_issues': perfection_issues,
            'priority_concerns': priority_concerns,
            'collateral_coverage': self._calculate_collateral_coverage(collateral),
            'recommendations': self._generate_collateral_recommendations(risk_level, perfection_issues)
        }
    
    async def _evaluate_guarantees(self, loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Evaluate guaranty enforceability"""
        guarantees = loan_terms.get('guarantees', [])
        
        enforceability_issues = []
        guarantor_risks = []
        
        for guaranty in guarantees:
            guarantor = guaranty.get('guarantor', {})
            
            # Check guarantor capacity
            if not guarantor.get('legal_capacity', True):
                enforceability_issues.append('guarantor_lacks_capacity')
            
            # Check for fraud or duress
            if guaranty.get('fraud_risk', False):
                enforceability_issues.append('fraud_or_duress_risk')
            
            # Check guarantor financial strength
            if guarantor.get('financial_strength', 'weak') == 'weak':
                guarantor_risks.append('weak_guarantor')
        
        # Assess enforceability
        if len(enforceability_issues) > 0:
            risk_level = 'high'
        elif len(guarantor_risks) > 0:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'risk_level': risk_level,
            'enforceability_issues': enforceability_issues,
            'guarantor_risks': guarantor_risks,
            'guaranty_coverage': self._calculate_guaranty_coverage(guarantees),
            'recommendations': self._generate_guaranty_recommendations(risk_level, enforceability_issues)
        }
    
    async def _analyze_cross_defaults(self, loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze cross-default provisions"""
        cross_default_provisions = loan_terms.get('cross_default_provisions', {})
        existing_obligations = loan_terms.get('existing_obligations', [])
        
        default_triggers = []
        acceleration_risks = []
        
        # Analyze cross-default triggers
        for obligation in existing_obligations:
            if obligation.get('default_risk', False):
                default_triggers.append(obligation.get('obligation_id', 'unknown'))
            
            if obligation.get('acceleration_risk', False):
                acceleration_risks.append(obligation.get('obligation_id', 'unknown'))
        
        # Assess cross-default risk
        if len(default_triggers) > 0:
            risk_level = 'high'
        elif len(acceleration_risks) > 0:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'risk_level': risk_level,
            'default_triggers': default_triggers,
            'acceleration_risks': acceleration_risks,
            'cross_default_coverage': cross_default_provisions.get('coverage', 'standard'),
            'recommendations': self._generate_cross_default_recommendations(risk_level, default_triggers)
        }
    
    def _calculate_legal_risk_score(self, legal_risk_factors: Dict[str, Any]) -> float:
        """Calculate overall legal risk score"""
        risk_scores = {
            'low': 0.2,
            'medium': 0.5,
            'high': 0.8,
            'very_high': 1.0
        }
        
        total_score = 0
        factor_count = 0
        
        for factor_name, factor_data in legal_risk_factors.items():
            if isinstance(factor_data, dict) and 'risk_level' in factor_data:
                risk_level = factor_data['risk_level']
                score = risk_scores.get(risk_level, 0.5)
                total_score += score
                factor_count += 1
        
        if factor_count > 0:
            return total_score / factor_count
        else:
            return 0.5  # Default moderate risk
    
    async def _identify_compliance_issues(self, borrower_profile: Dict[str, Any], loan_terms: Dict[str, Any]) -> List[str]:
        """Identify compliance issues"""
        issues = []
        
        # Check fair lending compliance
        fair_lending_check = await self.fair_lending_analyzer.check_compliance(borrower_profile, loan_terms)
        if not fair_lending_check['compliant']:
            issues.extend(fair_lending_check['violations'])
        
        # Check usury compliance
        usury_check = self._check_usury_compliance(loan_terms)
        if not usury_check['compliant']:
            issues.append('usury_law_violation')
        
        # Check disclosure requirements
        disclosure_check = self._check_disclosure_compliance(loan_terms)
        if not disclosure_check['compliant']:
            issues.extend(disclosure_check['violations'])
        
        return issues
    
    def _generate_mitigation_strategies(self, legal_risk_factors: Dict[str, Any], compliance_issues: List[str]) -> List[str]:
        """Generate risk mitigation strategies"""
        strategies = []
        
        # Litigation risk mitigation
        if legal_risk_factors.get('litigation_exposure', {}).get('risk_level') == 'high':
            strategies.extend([
                'obtain_litigation_insurance',
                'require_litigation_escrow',
                'implement_litigation_monitoring'
            ])
        
        # Regulatory risk mitigation
        if legal_risk_factors.get('regulatory_compliance', {}).get('risk_level') == 'high':
            strategies.extend([
                'require_compliance_certification',
                'implement_compliance_monitoring',
                'obtain_regulatory_opinion'
            ])
        
        # Collateral risk mitigation
        if legal_risk_factors.get('collateral_enforceability', {}).get('risk_level') == 'high':
            strategies.extend([
                'perfect_all_security_interests',
                'obtain_priority_opinion',
                'require_additional_collateral'
            ])
        
        # Compliance issue mitigation
        for issue in compliance_issues:
            if 'fair_lending' in issue.lower():
                strategies.append('implement_fair_lending_protocols')
            elif 'usury' in issue.lower():
                strategies.append('verify_interest_rate_compliance')
            elif 'disclosure' in issue.lower():
                strategies.append('enhance_disclosure_procedures')
        
        return strategies
    
    def _generate_approval_recommendation(self, legal_risk_score: float, compliance_issues: List[str]) -> str:
        """Generate approval recommendation"""
        if legal_risk_score > 0.7 or len(compliance_issues) > 2:
            return 'decline'
        elif legal_risk_score > 0.5 or len(compliance_issues) > 0:
            return 'conditional_approval'
        else:
            return 'approve'
    
    async def fair_lending_compliance_check(self, underwriting_decision: Dict[str, Any], borrower_data: Dict[str, Any]) -> Dict[str, Any]:
        """Ensure underwriting decisions comply with fair lending laws"""
        compliance_checks = {
            'ecoa_compliance': await self._check_ecoa_violations(underwriting_decision, borrower_data),
            'fair_housing_act': await self._assess_fha_compliance(underwriting_decision, borrower_data),
            'cra_considerations': await self._evaluate_cra_impact(underwriting_decision),
            'disparate_impact': await self._analyze_disparate_impact(underwriting_decision)
        }
        
        return compliance_checks
    
    async def _check_ecoa_violations(self, underwriting_decision: Dict[str, Any], borrower_data: Dict[str, Any]) -> Dict[str, Any]:
        """Check for ECOA violations"""
        protected_characteristics = ['race', 'color', 'religion', 'national_origin', 'sex', 'marital_status', 'age']
        
        violations = []
        for characteristic in protected_characteristics:
            if characteristic in underwriting_decision.get('decision_factors', []):
                violations.append(f'prohibited_consideration_of_{characteristic}')
        
        return {
            'compliant': len(violations) == 0,
            'violations': violations,
            'recommendations': ['remove_protected_characteristics_from_decision_process']
        }
    
    async def _assess_fha_compliance(self, underwriting_decision: Dict[str, Any], borrower_data: Dict[str, Any]) -> Dict[str, Any]:
        """Assess Fair Housing Act compliance"""
        # FHA applies to housing-related loans
        if underwriting_decision.get('loan_type') in ['mortgage', 'home_equity', 'construction']:
            protected_characteristics = ['race', 'color', 'religion', 'sex', 'national_origin', 'familial_status', 'disability']
            
            violations = []
            for characteristic in protected_characteristics:
                if characteristic in underwriting_decision.get('decision_factors', []):
                    violations.append(f'fha_prohibited_consideration_of_{characteristic}')
            
            return {
                'compliant': len(violations) == 0,
                'violations': violations,
                'recommendations': ['ensure_fha_compliance_for_housing_loans']
            }
        else:
            return {
                'compliant': True,
                'violations': [],
                'recommendations': ['fha_not_applicable']
            }
    
    async def _evaluate_cra_impact(self, underwriting_decision: Dict[str, Any]) -> Dict[str, Any]:
        """Evaluate Community Reinvestment Act impact"""
        # CRA applies to banks and thrifts
        if underwriting_decision.get('lender_type') in ['bank', 'thrift']:
            community_impact = underwriting_decision.get('community_impact', 'neutral')
            
            if community_impact == 'negative':
                return {
                    'compliant': False,
                    'issues': ['negative_community_impact'],
                    'recommendations': ['consider_cra_requirements']
                }
            else:
                return {
                    'compliant': True,
                    'issues': [],
                    'recommendations': ['maintain_cra_compliance']
                }
        else:
            return {
                'compliant': True,
                'issues': [],
                'recommendations': ['cra_not_applicable']
            }
    
    async def _analyze_disparate_impact(self, underwriting_decision: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze potential disparate impact"""
        # This would require statistical analysis of lending patterns
        return {
            'compliant': True,
            'issues': [],
            'recommendations': ['conduct_disparate_impact_analysis']
        }
    
    def _check_usury_compliance(self, loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Check usury law compliance"""
        interest_rate = loan_terms.get('interest_rate', 0)
        loan_type = loan_terms.get('loan_type', 'commercial')
        jurisdiction = loan_terms.get('jurisdiction', 'federal')
        
        # Simplified usury check
        if loan_type == 'consumer' and interest_rate > 0.36:  # 36% APR limit
            return {
                'compliant': False,
                'violations': ['usury_law_violation'],
                'recommendations': ['reduce_interest_rate_to_compliant_level']
            }
        else:
            return {
                'compliant': True,
                'violations': [],
                'recommendations': ['verify_state_specific_usury_limits']
            }
    
    def _check_disclosure_compliance(self, loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Check disclosure compliance"""
        required_disclosures = loan_terms.get('required_disclosures', [])
        provided_disclosures = loan_terms.get('provided_disclosures', [])
        
        missing_disclosures = []
        for disclosure in required_disclosures:
            if disclosure not in provided_disclosures:
                missing_disclosures.append(disclosure)
        
        return {
            'compliant': len(missing_disclosures) == 0,
            'violations': missing_disclosures,
            'recommendations': ['provide_missing_disclosures']
        }
    
    # Helper methods for risk assessment
    def _generate_litigation_recommendations(self, risk_level: str, total_exposure: float) -> List[str]:
        """Generate litigation risk recommendations"""
        if risk_level == 'high':
            return ['obtain_litigation_insurance', 'require_litigation_escrow', 'implement_monitoring']
        elif risk_level == 'medium':
            return ['monitor_litigation_developments', 'require_periodic_updates']
        else:
            return ['standard_litigation_monitoring']
    
    def _generate_regulatory_recommendations(self, risk_level: str, violations: List[Any]) -> List[str]:
        """Generate regulatory risk recommendations"""
        if risk_level == 'high':
            return ['obtain_regulatory_opinion', 'implement_compliance_program', 'require_certification']
        elif risk_level == 'medium':
            return ['enhance_compliance_monitoring', 'conduct_compliance_review']
        else:
            return ['maintain_compliance_program']
    
    def _generate_collateral_recommendations(self, risk_level: str, perfection_issues: List[str]) -> List[str]:
        """Generate collateral risk recommendations"""
        if risk_level == 'high':
            return ['perfect_all_security_interests', 'obtain_priority_opinion', 'require_additional_collateral']
        elif risk_level == 'medium':
            return ['review_perfection_status', 'monitor_priority_issues']
        else:
            return ['maintain_perfection_status']
    
    def _generate_guaranty_recommendations(self, risk_level: str, enforceability_issues: List[str]) -> List[str]:
        """Generate guaranty risk recommendations"""
        if risk_level == 'high':
            return ['obtain_legal_opinion', 'require_additional_guarantors', 'enhance_guaranty_documentation']
        elif risk_level == 'medium':
            return ['review_guaranty_enforceability', 'monitor_guarantor_status']
        else:
            return ['maintain_guaranty_documentation']
    
    def _generate_cross_default_recommendations(self, risk_level: str, default_triggers: List[str]) -> List[str]:
        """Generate cross-default risk recommendations"""
        if risk_level == 'high':
            return ['restructure_existing_obligations', 'obtain_waivers', 'implement_monitoring']
        elif risk_level == 'medium':
            return ['monitor_existing_obligations', 'review_cross_default_provisions']
        else:
            return ['standard_monitoring']
    
    def _calculate_compliance_score(self, compliance_status: Dict[str, Any]) -> float:
        """Calculate compliance score"""
        # Simplified compliance scoring
        if compliance_status.get('overall_status') == 'compliant':
            return 1.0
        elif compliance_status.get('overall_status') == 'mostly_compliant':
            return 0.8
        elif compliance_status.get('overall_status') == 'partially_compliant':
            return 0.5
        else:
            return 0.2
    
    def _calculate_collateral_coverage(self, collateral: Dict[str, Any]) -> float:
        """Calculate collateral coverage ratio"""
        total_collateral_value = sum(asset.get('value', 0) for asset in collateral.values())
        loan_amount = collateral.get('loan_amount', 1)
        
        if loan_amount > 0:
            return total_collateral_value / loan_amount
        else:
            return 0.0
    
    def _calculate_guaranty_coverage(self, guarantees: List[Dict[str, Any]]) -> float:
        """Calculate guaranty coverage"""
        total_guaranty_amount = sum(guaranty.get('amount', 0) for guaranty in guarantees)
        loan_amount = guarantees[0].get('loan_amount', 1) if guarantees else 1
        
        if loan_amount > 0:
            return total_guaranty_amount / loan_amount
        else:
            return 0.0


class FairLendingAnalyzer:
    """Fair lending compliance analyzer"""
    
    def __init__(self):
        self.fair_lending_rules = self._load_fair_lending_rules()
    
    def _load_fair_lending_rules(self) -> Dict[str, Any]:
        """Load fair lending rules"""
        return {
            'ecoa': {
                'protected_characteristics': ['race', 'color', 'religion', 'national_origin', 'sex', 'marital_status', 'age'],
                'prohibited_practices': ['discrimination', 'discouragement', 'unequal_terms']
            },
            'fair_housing': {
                'protected_characteristics': ['race', 'color', 'religion', 'sex', 'national_origin', 'familial_status', 'disability'],
                'covered_transactions': ['mortgage', 'home_equity', 'construction']
            }
        }
    
    async def check_compliance(self, borrower_data: Dict[str, Any], loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Check fair lending compliance"""
        ecoa_check = await self._check_ecoa_compliance(borrower_data, loan_terms)
        fha_check = await self._check_fha_compliance(borrower_data, loan_terms)
        
        violations = ecoa_check['violations'] + fha_check['violations']
        
        return {
            'compliant': len(violations) == 0,
            'violations': violations,
            'ecoa_compliance': ecoa_check,
            'fha_compliance': fha_check
        }
    
    async def _check_ecoa_compliance(self, borrower_data: Dict[str, Any], loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Check ECOA compliance"""
        violations = []
        
        # Check for prohibited considerations
        decision_factors = loan_terms.get('decision_factors', [])
        for characteristic in self.fair_lending_rules['ecoa']['protected_characteristics']:
            if characteristic in decision_factors:
                violations.append(f'ecoa_prohibited_consideration_of_{characteristic}')
        
        return {
            'compliant': len(violations) == 0,
            'violations': violations
        }
    
    async def _check_fha_compliance(self, borrower_data: Dict[str, Any], loan_terms: Dict[str, Any]) -> Dict[str, Any]:
        """Check Fair Housing Act compliance"""
        violations = []
        
        # FHA only applies to housing-related loans
        if loan_terms.get('loan_type') in self.fair_lending_rules['fair_housing']['covered_transactions']:
            decision_factors = loan_terms.get('decision_factors', [])
            for characteristic in self.fair_lending_rules['fair_housing']['protected_characteristics']:
                if characteristic in decision_factors:
                    violations.append(f'fha_prohibited_consideration_of_{characteristic}')
        
        return {
            'compliant': len(violations) == 0,
            'violations': violations
        }


class CollateralAnalyzer:
    """Collateral analysis and valuation"""
    
    def __init__(self):
        self.collateral_standards = self._load_collateral_standards()
    
    def _load_collateral_standards(self) -> Dict[str, Any]:
        """Load collateral analysis standards"""
        return {
            'perfection_requirements': {
                'real_estate': 'recording_in_real_property_records',
                'personal_property': 'filing_ucc_financing_statement',
                'intellectual_property': 'filing_with_uspto_or_copyright_office'
            },
            'valuation_methods': {
                'real_estate': 'appraisal_or_market_analysis',
                'equipment': 'depreciated_replacement_cost',
                'inventory': 'liquidation_value',
                'accounts_receivable': 'aging_analysis'
            }
        }
    
    async def analyze_collateral(self, collateral: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze collateral adequacy and enforceability"""
        analysis = {
            'perfection_status': await self._check_perfection_status(collateral),
            'valuation_analysis': await self._conduct_valuation_analysis(collateral),
            'priority_analysis': await self._analyze_priority_issues(collateral)
        }
        
        return analysis
    
    async def _check_perfection_status(self, collateral: Dict[str, Any]) -> Dict[str, Any]:
        """Check perfection status of security interests"""
        perfection_issues = []
        
        for asset_type, asset_info in collateral.items():
            if not asset_info.get('perfected', False):
                perfection_issues.append(f"{asset_type}_not_perfected")
        
        return {
            'all_perfected': len(perfection_issues) == 0,
            'perfection_issues': perfection_issues
        }
    
    async def _conduct_valuation_analysis(self, collateral: Dict[str, Any]) -> Dict[str, Any]:
        """Conduct collateral valuation analysis"""
        total_value = 0
        valuation_issues = []
        
        for asset_type, asset_info in collateral.items():
            value = asset_info.get('value', 0)
            total_value += value
            
            if value == 0:
                valuation_issues.append(f"{asset_type}_no_value")
        
        return {
            'total_value': total_value,
            'valuation_issues': valuation_issues
        }
    
    async def _analyze_priority_issues(self, collateral: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze priority issues"""
        priority_issues = []
        
        for asset_type, asset_info in collateral.items():
            if asset_info.get('priority_risk', False):
                priority_issues.append(f"{asset_type}_priority_risk")
        
        return {
            'priority_issues': priority_issues,
            'priority_clear': len(priority_issues) == 0
        }


class GuarantyAnalyzer:
    """Guaranty analysis and enforceability"""
    
    def __init__(self):
        self.guaranty_standards = self._load_guaranty_standards()
    
    def _load_guaranty_standards(self) -> Dict[str, Any]:
        """Load guaranty analysis standards"""
        return {
            'enforceability_requirements': {
                'legal_capacity': 'guarantor_must_have_legal_capacity',
                'consideration': 'adequate_consideration_required',
                'writing_requirement': 'statute_of_frauds_compliance',
                'voluntary_execution': 'no_fraud_or_duress'
            },
            'financial_analysis': {
                'net_worth': 'guarantor_net_worth_analysis',
                'cash_flow': 'guarantor_cash_flow_analysis',
                'existing_obligations': 'existing_debt_analysis'
            }
        }
    
    async def analyze_guaranty(self, guaranty: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze guaranty enforceability and adequacy"""
        analysis = {
            'enforceability_analysis': await self._analyze_enforceability(guaranty),
            'financial_analysis': await self._analyze_guarantor_financials(guaranty),
            'risk_assessment': await self._assess_guaranty_risk(guaranty)
        }
        
        return analysis
    
    async def _analyze_enforceability(self, guaranty: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze guaranty enforceability"""
        enforceability_issues = []
        
        if not guaranty.get('legal_capacity', True):
            enforceability_issues.append('guarantor_lacks_capacity')
        
        if not guaranty.get('adequate_consideration', True):
            enforceability_issues.append('inadequate_consideration')
        
        if not guaranty.get('in_writing', True):
            enforceability_issues.append('writing_requirement_not_met')
        
        if guaranty.get('fraud_or_duress', False):
            enforceability_issues.append('fraud_or_duress_risk')
        
        return {
            'enforceable': len(enforceability_issues) == 0,
            'enforceability_issues': enforceability_issues
        }
    
    async def _analyze_guarantor_financials(self, guaranty: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze guarantor financial strength"""
        guarantor = guaranty.get('guarantor', {})
        
        net_worth = guarantor.get('net_worth', 0)
        annual_income = guarantor.get('annual_income', 0)
        existing_debt = guarantor.get('existing_debt', 0)
        
        debt_to_income = existing_debt / annual_income if annual_income > 0 else float('inf')
        
        return {
            'net_worth': net_worth,
            'annual_income': annual_income,
            'debt_to_income_ratio': debt_to_income,
            'financial_strength': self._assess_financial_strength(net_worth, debt_to_income)
        }
    
    async def _assess_guaranty_risk(self, guaranty: Dict[str, Any]) -> Dict[str, Any]:
        """Assess guaranty risk"""
        enforceability_analysis = await self._analyze_enforceability(guaranty)
        financial_analysis = await self._analyze_guarantor_financials(guaranty)
        
        risk_factors = []
        
        if not enforceability_analysis['enforceable']:
            risk_factors.append('enforceability_risk')
        
        if financial_analysis['financial_strength'] == 'weak':
            risk_factors.append('financial_weakness_risk')
        
        if len(risk_factors) > 1:
            risk_level = 'high'
        elif len(risk_factors) == 1:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'risk_level': risk_level,
            'risk_factors': risk_factors
        }
    
    def _assess_financial_strength(self, net_worth: float, debt_to_income: float) -> str:
        """Assess guarantor financial strength"""
        if net_worth > 1000000 and debt_to_income < 0.4:
            return 'strong'
        elif net_worth > 500000 and debt_to_income < 0.6:
            return 'adequate'
        else:
            return 'weak' 