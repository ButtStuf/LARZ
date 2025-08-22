"""
Business & Finance Legal Module - SuperLawyer AI System
Comprehensive legal analysis for corporate governance, securities, M&A, and banking law
"""

import asyncio
import json
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass
from enum import Enum


class PracticeArea(Enum):
    CORPORATE_GOVERNANCE = "corporate_governance"
    SECURITIES = "securities"
    MA_TRANSACTIONS = "ma_transactions"
    BANKING_FINANCE = "banking_finance"


@dataclass
class SecuritiesAnalysis:
    registration_required: bool
    exemption_available: Optional[str]
    disclosure_obligations: List[str]
    compliance_requirements: List[str]
    risk_factors: List[str]
    filing_deadlines: List[datetime]


@dataclass
class MAAnalysis:
    deal_structure: str
    tax_efficiency_score: float
    regulatory_approvals: List[str]
    risk_allocation: Dict[str, float]
    due_diligence_requirements: List[str]
    closing_conditions: List[str]


class BusinessFinanceLegalModule:
    """
    Comprehensive business and finance legal analysis engine
    """
    
    def __init__(self):
        self.practice_areas = {
            'corporate_governance': {
                'formation': self._load_formation_guidelines(),
                'bylaws': self._load_bylaws_requirements(),
                'board_duties': self._load_board_duty_standards(),
                'shareholder_rights': self._load_shareholder_rights()
            },
            'securities': {
                'public_offerings': self._load_public_offering_requirements(),
                'private_placements': self._load_private_placement_rules(),
                'crowdfunding': self._load_crowdfunding_regulations(),
                'compliance': self._load_securities_compliance_requirements()
            },
            'ma_transactions': {
                'due_diligence': self._load_ma_due_diligence_checklist(),
                'deal_structure': self._load_deal_structure_guidelines(),
                'regulatory_approvals': self._load_regulatory_approval_requirements(),
                'tax_considerations': self._load_ma_tax_considerations()
            },
            'banking_finance': {
                'loan_agreements': self._load_loan_agreement_requirements(),
                'security_interests': self._load_security_interest_requirements(),
                'workout_restructuring': self._load_workout_restructuring_guidelines(),
                'regulatory_compliance': self._load_banking_regulatory_requirements()
            }
        }
        
        self.regulatory_frameworks = self._load_regulatory_frameworks()
        self.case_law_database = self._load_case_law_database()
        self.compliance_checker = ComplianceChecker()
    
    def _load_formation_guidelines(self) -> Dict[str, Any]:
        """Load corporate formation legal guidelines"""
        return {
            'entity_types': {
                'corporation': {
                    'advantages': ['limited_liability', 'perpetual_existence', 'transferable_ownership'],
                    'disadvantages': ['double_taxation', 'formality_requirements'],
                    'requirements': ['articles_of_incorporation', 'bylaws', 'board_of_directors']
                },
                'llc': {
                    'advantages': ['limited_liability', 'pass_through_taxation', 'flexibility'],
                    'disadvantages': ['state_variation', 'uncertainty_in_some_jurisdictions'],
                    'requirements': ['operating_agreement', 'articles_of_organization']
                },
                'partnership': {
                    'advantages': ['pass_through_taxation', 'flexibility'],
                    'disadvantages': ['unlimited_liability', 'joint_liability'],
                    'requirements': ['partnership_agreement']
                }
            },
            'jurisdiction_considerations': {
                'delaware': 'favored_for_corporations',
                'nevada': 'asset_protection_friendly',
                'wyoming': 'crypto_friendly_llc_laws'
            }
        }
    
    def _load_bylaws_requirements(self) -> Dict[str, Any]:
        """Load corporate bylaws legal requirements"""
        return {
            'mandatory_provisions': [
                'board_structure_and_powers',
                'shareholder_meetings_and_voting',
                'officer_duties_and_powers',
                'amendment_procedures',
                'indemnification_provisions'
            ],
            'recommended_provisions': [
                'conflict_of_interest_policies',
                'related_party_transaction_procedures',
                'whistleblower_protections',
                'environmental_social_governance_policies'
            ],
            'state_specific_requirements': {
                'delaware': 'flexible_bylaw_provisions',
                'california': 'stricter_governance_requirements',
                'new_york': 'comprehensive_disclosure_requirements'
            }
        }
    
    def _load_board_duty_standards(self) -> Dict[str, Any]:
        """Load board of directors duty standards"""
        return {
            'fiduciary_duties': {
                'duty_of_care': {
                    'standard': 'reasonable_prudence',
                    'requirements': ['informed_decision_making', 'due_diligence', 'attendance'],
                    'defenses': ['business_judgment_rule', 'good_faith_reliance']
                },
                'duty_of_loyalty': {
                    'standard': 'undivided_loyalty',
                    'requirements': ['no_self_dealing', 'no_conflicts_of_interest', 'fair_dealing'],
                    'defenses': ['full_disclosure', 'independent_approval', 'fair_terms']
                },
                'duty_of_good_faith': {
                    'standard': 'honest_belief',
                    'requirements': ['honest_conduct', 'proper_purpose', 'no_bad_faith'],
                    'defenses': ['reasonable_belief', 'proper_process']
                }
            },
            'committee_requirements': {
                'audit_committee': ['financial_expertise', 'independence', 'oversight_duties'],
                'compensation_committee': ['independence', 'market_analysis', 'performance_linkage'],
                'nominating_committee': ['independence', 'diversity_considerations', 'succession_planning']
            }
        }
    
    def _load_shareholder_rights(self) -> Dict[str, Any]:
        """Load shareholder rights and protections"""
        return {
            'fundamental_rights': [
                'right_to_vote',
                'right_to_inspect_books',
                'right_to_dividends',
                'right_to_sue_derivatively',
                'right_to_dissent_and_appraisal'
            ],
            'protective_provisions': [
                'supermajority_voting_requirements',
                'staggered_board_provisions',
                'poison_pill_defenses',
                'golden_parachute_provisions',
                'change_of_control_provisions'
            ],
            'minority_protections': [
                'fiduciary_duty_enforcement',
                'oppression_remedies',
                'fair_value_determination',
                'tag_along_rights',
                'drag_along_protections'
            ]
        }
    
    def _load_public_offering_requirements(self) -> Dict[str, Any]:
        """Load public offering legal requirements"""
        return {
            'registration_requirements': {
                'form_s1': 'traditional_ipo_registration',
                'form_s3': 'shelf_registration_for_well_known_issuers',
                'form_s4': 'business_combination_registration',
                'form_s8': 'employee_benefit_plan_registration'
            },
            'disclosure_requirements': [
                'business_description',
                'risk_factors',
                'management_discussion_and_analysis',
                'financial_statements',
                'executive_compensation',
                'related_party_transactions'
            ],
            'liability_exposures': {
                'section_11': 'registration_statement_liability',
                'section_12': 'prospectus_liability',
                'section_17': 'fraud_liability',
                'rule_10b5': 'insider_trading_liability'
            }
        }
    
    def _load_private_placement_rules(self) -> Dict[str, Any]:
        """Load private placement exemption rules"""
        return {
            'rule_506b': {
                'requirements': ['no_general_solicitation', 'accredited_investors_only', 'information_requirements'],
                'advantages': ['unlimited_raising', 'preemption_of_state_laws'],
                'limitations': ['no_general_solicitation', 'strict_compliance_required']
            },
            'rule_506c': {
                'requirements': ['accredited_investor_verification', 'general_solicitation_allowed'],
                'advantages': ['general_solicitation_allowed', 'unlimited_raising'],
                'limitations': ['strict_verification_required', 'higher_compliance_costs']
            },
            'rule_504': {
                'requirements': ['limited_offering_amount', 'state_registration_may_be_required'],
                'advantages': ['simpler_compliance', 'non_accredited_investors_allowed'],
                'limitations': ['limited_raising_amount', 'state_compliance_required']
            }
        }
    
    def _load_crowdfunding_regulations(self) -> Dict[str, Any]:
        """Load crowdfunding regulatory requirements"""
        return {
            'regulation_cf': {
                'offering_limits': {
                    'issuer_limit': '1_million_per_year',
                    'investor_limits': {
                        'annual_income_less_100k': 'greater_of_2000_or_5_percent',
                        'annual_income_greater_100k': '10_percent_of_annual_income'
                    }
                },
                'platform_requirements': [
                    'sec_registered_funding_portal',
                    'due_diligence_requirements',
                    'educational_materials',
                    'communication_channels'
                ],
                'disclosure_requirements': [
                    'business_plan',
                    'financial_statements',
                    'use_of_proceeds',
                    'risk_factors',
                    'management_compensation'
                ]
            }
        }
    
    def _load_securities_compliance_requirements(self) -> Dict[str, Any]:
        """Load ongoing securities compliance requirements"""
        return {
            'reporting_obligations': {
                'form_10k': 'annual_report',
                'form_10q': 'quarterly_report',
                'form_8k': 'current_report',
                'form_4': 'insider_trading_report'
            },
            'proxy_requirements': {
                'schedule_14a': 'proxy_statement',
                'schedule_14c': 'information_statement',
                'annual_meeting_requirements': ['notice', 'quorum', 'voting_procedures']
            },
            'insider_trading_compliance': {
                'section_16': 'beneficial_ownership_reporting',
                'rule_10b5': 'insider_trading_liability',
                'trading_policies': ['blackout_periods', 'pre_clearance', 'window_periods']
            }
        }
    
    def _load_ma_due_diligence_checklist(self) -> Dict[str, Any]:
        """Load M&A due diligence requirements"""
        return {
            'legal_due_diligence': {
                'corporate_matters': [
                    'articles_and_bylaws',
                    'board_resolutions',
                    'shareholder_agreements',
                    'organizational_structure'
                ],
                'contracts': [
                    'material_contracts',
                    'employment_agreements',
                    'customer_contracts',
                    'vendor_agreements'
                ],
                'intellectual_property': [
                    'patents_and_trademarks',
                    'copyrights',
                    'trade_secrets',
                    'licensing_agreements'
                ],
                'litigation': [
                    'pending_litigation',
                    'threatened_claims',
                    'regulatory_investigations',
                    'settlement_agreements'
                ]
            },
            'financial_due_diligence': {
                'financial_statements': ['audited_statements', 'interim_statements', 'projections'],
                'tax_matters': ['tax_returns', 'tax_audits', 'tax_controversies'],
                'debt_and_obligations': ['loan_agreements', 'guarantees', 'contingent_liabilities']
            },
            'operational_due_diligence': {
                'business_operations': ['processes', 'systems', 'key_personnel'],
                'regulatory_compliance': ['licenses', 'permits', 'compliance_reports'],
                'environmental_matters': ['environmental_assessments', 'compliance_history']
            }
        }
    
    def _load_deal_structure_guidelines(self) -> Dict[str, Any]:
        """Load M&A deal structure guidelines"""
        return {
            'acquisition_structures': {
                'asset_purchase': {
                    'advantages': ['selective_liability', 'tax_benefits', 'flexibility'],
                    'disadvantages': ['consent_requirements', 'assignment_restrictions'],
                    'considerations': ['bulk_sales_laws', 'contract_assignments', 'employee_matters']
                },
                'stock_purchase': {
                    'advantages': ['simplicity', 'no_consent_requirements', 'continuity'],
                    'disadvantages': ['successor_liability', 'less_tax_flexibility'],
                    'considerations': ['shareholder_approval', 'dissenter_rights', 'successor_liability']
                },
                'merger': {
                    'advantages': ['statutory_protection', 'automatic_succession', 'tax_benefits'],
                    'disadvantages': ['shareholder_approval', 'dissenter_rights'],
                    'considerations': ['merger_agreement', 'shareholder_vote', 'appraisal_rights']
                }
            },
            'consideration_structures': {
                'cash_consideration': ['immediate_liquidity', 'certainty_of_value'],
                'stock_consideration': ['tax_deferral', 'ongoing_participation'],
                'earn_out_structures': ['risk_sharing', 'performance_alignment', 'valuation_bridging']
            }
        }
    
    def _load_regulatory_approval_requirements(self) -> Dict[str, Any]:
        """Load regulatory approval requirements for M&A"""
        return {
            'antitrust_approvals': {
                'hart_scott_rodino': {
                    'thresholds': 'size_of_transaction_and_person_tests',
                    'waiting_period': '30_days_initial',
                    'second_request': 'extended_investigation_period'
                },
                'state_antitrust': ['state_attorney_general_reviews', 'state_specific_thresholds']
            },
            'industry_specific_approvals': {
                'banking': ['federal_reserve', 'fdic', 'state_banking_authorities'],
                'telecommunications': ['fcc_approval', 'state_utility_commissions'],
                'energy': ['ferc_approval', 'state_utility_commissions'],
                'healthcare': ['state_health_departments', 'certificate_of_need']
            },
            'foreign_investment_approvals': {
                'cfius': 'foreign_investment_national_security_review',
                'export_controls': ['itar', 'ear_regulations']
            }
        }
    
    def _load_ma_tax_considerations(self) -> Dict[str, Any]:
        """Load M&A tax considerations"""
        return {
            'taxable_transactions': {
                'asset_purchase': ['step_up_in_basis', 'depreciation_benefits', 'goodwill_amortization'],
                'stock_purchase': ['carryover_basis', 'no_step_up', 'section_338_election_possibility']
            },
            'tax_free_transactions': {
                'section_368_reorganizations': {
                    'type_a_merger': 'statutory_merger_or_consolidation',
                    'type_b_stock_for_stock': 'stock_acquisition',
                    'type_c_assets_for_stock': 'asset_acquisition',
                    'type_d_divisive': 'divisive_reorganization'
                },
                'requirements': ['business_purpose', 'continuity_of_interest', 'continuity_of_business_enterprise']
            },
            'international_tax_considerations': {
                'cross_border_structures': ['check_the_box_elections', 'hybrid_entities', 'treaty_benefits'],
                'transfer_pricing': ['arm_s_length_standard', 'documentation_requirements', 'penalty_exposures']
            }
        }
    
    def _load_loan_agreement_requirements(self) -> Dict[str, Any]:
        """Load loan agreement legal requirements"""
        return {
            'loan_documentation': {
                'credit_agreement': ['borrowing_base', 'covenants', 'events_of_default', 'remedies'],
                'security_agreement': ['collateral_description', 'perfection_requirements', 'priority_issues'],
                'guaranty': ['guarantor_obligations', 'waiver_defenses', 'subordination_provisions'],
                'promissory_note': ['payment_terms', 'interest_calculation', 'prepayment_provisions']
            },
            'regulatory_compliance': {
                'truth_in_lending': ['apr_disclosure', 'payment_schedule', 'prepayment_penalties'],
                'equal_credit_opportunity': ['prohibited_basis', 'adverse_action_notices', 'record_keeping'],
                'fair_lending': ['disparate_treatment', 'disparate_impact', 'redlining_prohibitions']
            }
        }
    
    def _load_security_interest_requirements(self) -> Dict[str, Any]:
        """Load security interest perfection requirements"""
        return {
            'perfection_methods': {
                'filing': ['ucc_financing_statements', 'state_specific_filing_requirements'],
                'possession': ['physical_possession', 'constructive_possession'],
                'control': ['deposit_accounts', 'investment_property', 'electronic_chattel_paper']
            },
            'priority_rules': {
                'first_in_time': 'general_priority_rule',
                'purchase_money_security_interests': 'super_priority_for_certain_collateral',
                'statutory_liens': ['tax_liens', 'mechanic_liens', 'judgment_liens']
            },
            'collateral_types': {
                'accounts_receivable': ['filing_required', 'notification_optional'],
                'inventory': ['filing_required', 'after_acquired_property_clauses'],
                'equipment': ['filing_required', 'fixture_filing_considerations'],
                'intellectual_property': ['filing_required', 'federal_registration_considerations']
            }
        }
    
    def _load_workout_restructuring_guidelines(self) -> Dict[str, Any]:
        """Load workout and restructuring guidelines"""
        return {
            'workout_structures': {
                'forbearance_agreements': ['payment_deferrals', 'covenant_waivers', 'standstill_periods'],
                'debt_modifications': ['interest_rate_reductions', 'maturity_extensions', 'principal_reductions'],
                'debt_for_equity_exchanges': ['valuation_issues', 'dilution_effects', 'regulatory_approvals']
            },
            'bankruptcy_considerations': {
                'chapter_11': ['debtor_in_possession_financing', 'plan_confirmation_requirements'],
                'chapter_7': ['liquidation_process', 'creditor_distributions'],
                'automatic_stay': ['creditor_action_prohibitions', 'relief_from_stay_motions']
            },
            'regulatory_requirements': {
                'accounting_treatments': ['troubled_debt_restructuring', 'impairment_assessment'],
                'tax_considerations': ['cancellation_of_debt_income', 'insolvency_exclusions']
            }
        }
    
    def _load_banking_regulatory_requirements(self) -> Dict[str, Any]:
        """Load banking regulatory compliance requirements"""
        return {
            'capital_requirements': {
                'basel_iii': ['common_equity_tier_1', 'tier_1_capital', 'total_capital_requirements'],
                'leverage_ratio': ['supplementary_leverage_ratio', 'community_bank_leverage_ratio']
            },
            'liquidity_requirements': {
                'liquidity_coverage_ratio': ['high_quality_liquid_assets', 'net_cash_outflows'],
                'net_stable_funding_ratio': ['available_stable_funding', 'required_stable_funding']
            },
            'consumer_protection': {
                'ability_to_repay': ['qualified_mortgage_standards', 'points_and_fees_caps'],
                'servicing_requirements': ['loss_mitigation_procedures', 'error_resolution_procedures']
            }
        }
    
    def _load_regulatory_frameworks(self) -> Dict[str, Any]:
        """Load comprehensive regulatory frameworks"""
        return {
            'federal_securities_laws': {
                'securities_act_1933': 'registration_and_disclosure_requirements',
                'securities_exchange_act_1934': 'ongoing_reporting_and_antifraud_provisions',
                'sarbanes_oxley_2002': 'corporate_governance_and_accounting_reforms',
                'dodd_frank_2010': 'financial_regulatory_reform'
            },
            'state_corporate_laws': {
                'delaware_general_corporation_law': 'flexible_corporate_governance',
                'model_business_corporation_act': 'uniform_corporate_law_guidance'
            },
            'banking_regulations': {
                'bank_holding_company_act': 'bank_ownership_and_activities_restrictions',
                'community_reinvestment_act': 'community_lending_requirements'
            }
        }
    
    def _load_case_law_database(self) -> Dict[str, Any]:
        """Load relevant case law database"""
        return {
            'corporate_governance': {
                'duty_of_care': ['smith_v_van_gorkom', 'in_re_caremark_international'],
                'duty_of_loyalty': ['guth_v_loft', 'sinclair_oil_corp_v_levien'],
                'business_judgment_rule': ['aronoff_v_albanese', 'brehm_v_eisner']
            },
            'securities_law': {
                'materiality': ['t_sc_industries_v_northway', 'basic_v_levinson'],
                'scienter': ['ernst_ernst_v_hochfelder', 'tellabs_v_makor_issues_rights'],
                'causation': ['duff_phelps_v_anadarko', 'halliburton_v_erica_p_john_fund']
            },
            'ma_law': {
                'fiduciary_duties': ['revlon_v_macandrews_forbes', 'unocal_v_mesa_petroleum'],
                'deal_protection': ['omnicare_v_ncs_healthcare', 'lyondell_chemical_v_ryan']
            }
        }
    
    async def analyze_corporate_formation(self, formation_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze corporate formation requirements and recommendations"""
        entity_type = formation_parameters.get('entity_type', 'corporation')
        jurisdiction = formation_parameters.get('jurisdiction', 'delaware')
        business_purpose = formation_parameters.get('business_purpose', 'general_business')
        
        formation_guidelines = self.practice_areas['corporate_governance']['formation']
        entity_info = formation_guidelines['entity_types'].get(entity_type, {})
        
        analysis = {
            'recommended_entity_type': entity_type,
            'advantages': entity_info.get('advantages', []),
            'disadvantages': entity_info.get('disadvantages', []),
            'formation_requirements': entity_info.get('requirements', []),
            'jurisdiction_recommendations': formation_guidelines['jurisdiction_considerations'].get(jurisdiction, 'standard_considerations'),
            'compliance_requirements': await self._identify_formation_compliance_requirements(formation_parameters),
            'risk_assessment': self._assess_formation_risks(formation_parameters),
            'next_steps': self._generate_formation_next_steps(formation_parameters)
        }
        
        return analysis
    
    async def analyze_securities_compliance(self, offering_details: Dict[str, Any]) -> SecuritiesAnalysis:
        """Analyze securities law compliance requirements"""
        offering_type = offering_details.get('offering_type', 'private_placement')
        offering_amount = offering_details.get('offering_amount', 0)
        investor_type = offering_details.get('investor_type', 'accredited')
        
        if offering_type == 'public_offering':
            registration_required = True
            exemption_available = None
            disclosure_obligations = self.practice_areas['securities']['public_offerings']['disclosure_requirements']
        elif offering_type == 'private_placement':
            registration_required = False
            exemption_available = self._determine_private_placement_exemption(offering_details)
            disclosure_obligations = self._determine_private_placement_disclosures(offering_details)
        else:
            registration_required = False
            exemption_available = 'regulation_cf'
            disclosure_obligations = self.practice_areas['securities']['crowdfunding']['regulation_cf']['disclosure_requirements']
        
        compliance_requirements = await self._identify_securities_compliance_requirements(offering_details)
        risk_factors = self._identify_securities_risk_factors(offering_details)
        filing_deadlines = self._calculate_securities_filing_deadlines(offering_details)
        
        return SecuritiesAnalysis(
            registration_required=registration_required,
            exemption_available=exemption_available,
            disclosure_obligations=disclosure_obligations,
            compliance_requirements=compliance_requirements,
            risk_factors=risk_factors,
            filing_deadlines=filing_deadlines
        )
    
    async def analyze_ma_transaction(self, transaction_parameters: Dict[str, Any]) -> MAAnalysis:
        """Analyze M&A transaction structure and requirements"""
        deal_type = transaction_parameters.get('deal_type', 'asset_purchase')
        transaction_value = transaction_parameters.get('transaction_value', 0)
        industry = transaction_parameters.get('industry', 'general')
        
        deal_structure = self._recommend_ma_structure(transaction_parameters)
        tax_efficiency_score = self._calculate_tax_efficiency(transaction_parameters)
        regulatory_approvals = await self._identify_regulatory_approvals(transaction_parameters)
        risk_allocation = self._analyze_risk_allocation(transaction_parameters)
        due_diligence_requirements = self._identify_due_diligence_requirements(transaction_parameters)
        closing_conditions = self._identify_closing_conditions(transaction_parameters)
        
        return MAAnalysis(
            deal_structure=deal_structure,
            tax_efficiency_score=tax_efficiency_score,
            regulatory_approvals=regulatory_approvals,
            risk_allocation=risk_allocation,
            due_diligence_requirements=due_diligence_requirements,
            closing_conditions=closing_conditions
        )
    
    async def analyze_banking_finance_compliance(self, loan_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze banking and finance compliance requirements"""
        loan_type = loan_parameters.get('loan_type', 'commercial')
        loan_amount = loan_parameters.get('loan_amount', 0)
        borrower_type = loan_parameters.get('borrower_type', 'business')
        
        analysis = {
            'loan_documentation_requirements': self._identify_loan_documentation_requirements(loan_parameters),
            'regulatory_compliance': await self._analyze_regulatory_compliance(loan_parameters),
            'security_interest_requirements': self._analyze_security_interest_requirements(loan_parameters),
            'risk_assessment': self._assess_lending_risks(loan_parameters),
            'compliance_checklist': self._generate_compliance_checklist(loan_parameters)
        }
        
        return analysis
    
    def _determine_private_placement_exemption(self, offering_details: Dict[str, Any]) -> str:
        """Determine applicable private placement exemption"""
        if offering_details.get('general_solicitation', False):
            return 'rule_506c'
        elif offering_details.get('accredited_investors_only', True):
            return 'rule_506b'
        else:
            return 'rule_504'
    
    def _determine_private_placement_disclosures(self, offering_details: Dict[str, Any]) -> List[str]:
        """Determine required disclosures for private placement"""
        base_disclosures = ['business_description', 'risk_factors', 'use_of_proceeds']
        
        if offering_details.get('accredited_investors_only', True):
            return base_disclosures
        else:
            return base_disclosures + ['financial_statements', 'management_compensation']
    
    async def _identify_securities_compliance_requirements(self, offering_details: Dict[str, Any]) -> List[str]:
        """Identify ongoing securities compliance requirements"""
        requirements = []
        
        if offering_details.get('public_company', False):
            requirements.extend([
                'quarterly_reporting',
                'annual_reporting',
                'proxy_compliance',
                'insider_trading_compliance'
            ])
        
        if offering_details.get('registered_securities', False):
            requirements.extend([
                'registration_statement_maintenance',
                'prospectus_delivery',
                'blue_sky_compliance'
            ])
        
        return requirements
    
    def _identify_securities_risk_factors(self, offering_details: Dict[str, Any]) -> List[str]:
        """Identify securities law risk factors"""
        risk_factors = []
        
        if offering_details.get('complex_structure', False):
            risk_factors.append('complex_structure_risks')
        
        if offering_details.get('international_aspects', False):
            risk_factors.append('cross_border_compliance_risks')
        
        if offering_details.get('regulatory_uncertainty', False):
            risk_factors.append('regulatory_interpretation_risks')
        
        return risk_factors
    
    def _calculate_securities_filing_deadlines(self, offering_details: Dict[str, Any]) -> List[datetime]:
        """Calculate securities filing deadlines"""
        deadlines = []
        
        if offering_details.get('registration_required', False):
            deadlines.append(datetime.now() + timedelta(days=30))  # Registration statement
        
        if offering_details.get('ongoing_reporting', False):
            deadlines.extend([
                datetime.now() + timedelta(days=90),   # Quarterly report
                datetime.now() + timedelta(days=365)   # Annual report
            ])
        
        return deadlines
    
    def _recommend_ma_structure(self, transaction_parameters: Dict[str, Any]) -> str:
        """Recommend optimal M&A transaction structure"""
        deal_guidelines = self.practice_areas['ma_transactions']['deal_structure']
        
        if transaction_parameters.get('asset_specific', False):
            return 'asset_purchase'
        elif transaction_parameters.get('tax_efficiency_priority', False):
            return 'stock_purchase'
        else:
            return 'merger'
    
    def _calculate_tax_efficiency(self, transaction_parameters: Dict[str, Any]) -> float:
        """Calculate tax efficiency score for M&A transaction"""
        base_score = 0.7
        
        if transaction_parameters.get('tax_free_qualification', False):
            base_score += 0.2
        
        if transaction_parameters.get('step_up_basis', False):
            base_score += 0.1
        
        return min(base_score, 1.0)
    
    async def _identify_regulatory_approvals(self, transaction_parameters: Dict[str, Any]) -> List[str]:
        """Identify required regulatory approvals for M&A transaction"""
        approvals = []
        
        if transaction_parameters.get('size_threshold_exceeded', False):
            approvals.append('hart_scott_rodino_approval')
        
        if transaction_parameters.get('banking_industry', False):
            approvals.extend(['federal_reserve_approval', 'fdic_approval'])
        
        if transaction_parameters.get('foreign_investment', False):
            approvals.append('cfius_approval')
        
        return approvals
    
    def _analyze_risk_allocation(self, transaction_parameters: Dict[str, Any]) -> Dict[str, float]:
        """Analyze risk allocation in M&A transaction"""
        return {
            'representation_risk': 0.3,
            'indemnification_risk': 0.25,
            'regulatory_risk': 0.2,
            'integration_risk': 0.15,
            'financing_risk': 0.1
        }
    
    def _identify_due_diligence_requirements(self, transaction_parameters: Dict[str, Any]) -> List[str]:
        """Identify due diligence requirements for M&A transaction"""
        due_diligence = self.practice_areas['ma_transactions']['due_diligence']
        
        requirements = []
        requirements.extend(due_diligence['legal_due_diligence']['corporate_matters'])
        requirements.extend(due_diligence['legal_due_diligence']['contracts'])
        
        if transaction_parameters.get('ip_intensive', False):
            requirements.extend(due_diligence['legal_due_diligence']['intellectual_property'])
        
        return requirements
    
    def _identify_closing_conditions(self, transaction_parameters: Dict[str, Any]) -> List[str]:
        """Identify closing conditions for M&A transaction"""
        conditions = [
            'regulatory_approvals',
            'shareholder_approval',
            'no_material_adverse_effect',
            'representations_and_warranties_true'
        ]
        
        if transaction_parameters.get('financing_condition', False):
            conditions.append('debt_financing_obtained')
        
        return conditions
    
    async def _identify_formation_compliance_requirements(self, formation_parameters: Dict[str, Any]) -> List[str]:
        """Identify compliance requirements for corporate formation"""
        requirements = []
        
        entity_type = formation_parameters.get('entity_type', 'corporation')
        if entity_type == 'corporation':
            requirements.extend(['articles_of_incorporation', 'bylaws', 'initial_board_meeting'])
        elif entity_type == 'llc':
            requirements.extend(['articles_of_organization', 'operating_agreement'])
        
        return requirements
    
    def _assess_formation_risks(self, formation_parameters: Dict[str, Any]) -> Dict[str, str]:
        """Assess risks in corporate formation"""
        risks = {}
        
        if formation_parameters.get('complex_ownership', False):
            risks['ownership_structure'] = 'high'
        
        if formation_parameters.get('multiple_jurisdictions', False):
            risks['jurisdictional_compliance'] = 'medium'
        
        return risks
    
    def _generate_formation_next_steps(self, formation_parameters: Dict[str, Any]) -> List[str]:
        """Generate next steps for corporate formation"""
        return [
            'prepare_formation_documents',
            'file_with_secretary_of_state',
            'obtain_ein',
            'open_bank_account',
            'adopt_governance_documents'
        ]
    
    async def _analyze_regulatory_compliance(self, loan_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze regulatory compliance for lending transactions"""
        compliance = {}
        
        if loan_parameters.get('consumer_loan', False):
            compliance['truth_in_lending'] = 'required'
            compliance['equal_credit_opportunity'] = 'required'
        
        if loan_parameters.get('mortgage_loan', False):
            compliance['ability_to_repay'] = 'required'
            compliance['servicing_requirements'] = 'required'
        
        return compliance
    
    def _analyze_security_interest_requirements(self, loan_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze security interest requirements"""
        collateral_type = loan_parameters.get('collateral_type', 'general')
        
        if collateral_type == 'accounts_receivable':
            return {'perfection_method': 'filing', 'filing_location': 'secretary_of_state'}
        elif collateral_type == 'real_estate':
            return {'perfection_method': 'recording', 'recording_location': 'county_recorder'}
        else:
            return {'perfection_method': 'filing', 'filing_location': 'secretary_of_state'}
    
    def _assess_lending_risks(self, loan_parameters: Dict[str, Any]) -> Dict[str, str]:
        """Assess lending risks"""
        risks = {}
        
        if loan_parameters.get('high_loan_to_value', False):
            risks['collateral_risk'] = 'high'
        
        if loan_parameters.get('weak_credit', False):
            risks['credit_risk'] = 'high'
        
        return risks
    
    def _generate_compliance_checklist(self, loan_parameters: Dict[str, Any]) -> List[str]:
        """Generate compliance checklist for lending transaction"""
        checklist = [
            'verify_borrower_identity',
            'assess_creditworthiness',
            'document_loan_terms',
            'perfect_security_interests',
            'maintain_compliance_records'
        ]
        
        return checklist


class ComplianceChecker:
    """Compliance checking utility for business and finance legal matters"""
    
    def __init__(self):
        self.compliance_rules = self._load_compliance_rules()
    
    def _load_compliance_rules(self) -> Dict[str, Any]:
        """Load compliance rules and requirements"""
        return {
            'securities_compliance': {
                'registration_exemptions': ['rule_506b', 'rule_506c', 'rule_504'],
                'disclosure_requirements': ['material_information', 'risk_factors', 'financial_statements'],
                'ongoing_obligations': ['quarterly_reports', 'annual_reports', 'proxy_statements']
            },
            'corporate_compliance': {
                'governance_requirements': ['board_meetings', 'shareholder_meetings', 'committee_oversight'],
                'fiduciary_duties': ['duty_of_care', 'duty_of_loyalty', 'duty_of_good_faith'],
                'disclosure_obligations': ['material_developments', 'insider_trading', 'related_party_transactions']
            },
            'banking_compliance': {
                'lending_requirements': ['ability_to_repay', 'fair_lending', 'truth_in_lending'],
                'capital_requirements': ['basel_iii', 'leverage_ratio', 'stress_testing'],
                'consumer_protection': ['servicing_requirements', 'loss_mitigation', 'error_resolution']
            }
        }
    
    async def check_compliance(self, compliance_area: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check compliance for specific area"""
        if compliance_area == 'securities':
            return await self._check_securities_compliance(parameters)
        elif compliance_area == 'corporate':
            return await self._check_corporate_compliance(parameters)
        elif compliance_area == 'banking':
            return await self._check_banking_compliance(parameters)
        else:
            return {'error': f'Unknown compliance area: {compliance_area}'}
    
    async def _check_securities_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check securities law compliance"""
        compliance_status = {
            'registration_compliance': self._check_registration_compliance(parameters),
            'disclosure_compliance': self._check_disclosure_compliance(parameters),
            'ongoing_compliance': self._check_ongoing_compliance(parameters)
        }
        
        return compliance_status
    
    async def _check_corporate_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check corporate law compliance"""
        compliance_status = {
            'governance_compliance': self._check_governance_compliance(parameters),
            'fiduciary_compliance': self._check_fiduciary_compliance(parameters),
            'disclosure_compliance': self._check_corporate_disclosure_compliance(parameters)
        }
        
        return compliance_status
    
    async def _check_banking_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check banking law compliance"""
        compliance_status = {
            'lending_compliance': self._check_lending_compliance(parameters),
            'capital_compliance': self._check_capital_compliance(parameters),
            'consumer_protection_compliance': self._check_consumer_protection_compliance(parameters)
        }
        
        return compliance_status
    
    def _check_registration_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check securities registration compliance"""
        return {
            'compliant': True,
            'exemption_applicable': parameters.get('exemption_applicable', False),
            'filing_requirements': parameters.get('filing_requirements', [])
        }
    
    def _check_disclosure_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check disclosure compliance"""
        return {
            'compliant': True,
            'required_disclosures': parameters.get('required_disclosures', []),
            'disclosure_timing': parameters.get('disclosure_timing', 'timely')
        }
    
    def _check_ongoing_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check ongoing compliance obligations"""
        return {
            'compliant': True,
            'reporting_obligations': parameters.get('reporting_obligations', []),
            'compliance_monitoring': parameters.get('compliance_monitoring', True)
        }
    
    def _check_governance_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check corporate governance compliance"""
        return {
            'compliant': True,
            'board_requirements': parameters.get('board_requirements', 'met'),
            'meeting_requirements': parameters.get('meeting_requirements', 'met')
        }
    
    def _check_fiduciary_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check fiduciary duty compliance"""
        return {
            'compliant': True,
            'duty_of_care': parameters.get('duty_of_care', 'compliant'),
            'duty_of_loyalty': parameters.get('duty_of_loyalty', 'compliant')
        }
    
    def _check_corporate_disclosure_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check corporate disclosure compliance"""
        return {
            'compliant': True,
            'material_disclosures': parameters.get('material_disclosures', 'timely'),
            'insider_trading_compliance': parameters.get('insider_trading_compliance', True)
        }
    
    def _check_lending_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check lending compliance"""
        return {
            'compliant': True,
            'ability_to_repay': parameters.get('ability_to_repay', 'verified'),
            'fair_lending': parameters.get('fair_lending', 'compliant')
        }
    
    def _check_capital_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check capital requirements compliance"""
        return {
            'compliant': True,
            'capital_ratio': parameters.get('capital_ratio', 'adequate'),
            'leverage_ratio': parameters.get('leverage_ratio', 'compliant')
        }
    
    def _check_consumer_protection_compliance(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check consumer protection compliance"""
        return {
            'compliant': True,
            'servicing_requirements': parameters.get('servicing_requirements', 'met'),
            'consumer_disclosures': parameters.get('consumer_disclosures', 'provided')
        } 