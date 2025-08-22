"""
RIPITUP Super Lawyer - Cryptocurrency & Digital Assets Legal Module
Advanced legal analysis for crypto, blockchain, and digital asset compliance
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import re

logger = logging.getLogger(__name__)

@dataclass
class TokenAnalysis:
    """Token classification and compliance analysis"""
    token_name: str
    token_type: str  # security, commodity, utility, etc.
    howey_test_result: Dict[str, Any]
    sec_guidance_applicable: List[str]
    regulatory_requirements: List[str]
    compliance_score: float
    risk_factors: List[str]
    recommendations: List[str]

@dataclass
class ComplianceAssessment:
    """Comprehensive compliance assessment"""
    project_name: str
    kyc_aml_requirements: Dict[str, Any]
    bsa_reporting_obligations: List[str]
    ofac_sanctions_check: Dict[str, Any]
    tax_implications: Dict[str, Any]
    securities_law_analysis: Dict[str, Any]
    commodity_determinations: Dict[str, Any]
    overall_compliance_score: float
    critical_risks: List[str]
    mitigation_strategies: List[str]

class CryptoLegalModule:
    """
    Advanced cryptocurrency and digital assets legal analysis module
    Implements comprehensive regulatory compliance and legal risk assessment
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.knowledge_areas = self._initialize_knowledge_areas()
        self.regulatory_frameworks = self._load_regulatory_frameworks()
        self.compliance_checklists = self._load_compliance_checklists()
        
        logger.info("Crypto Legal Module initialized")
    
    def _initialize_knowledge_areas(self) -> Dict[str, List[str]]:
        """Initialize comprehensive knowledge areas"""
        return {
            'regulatory_frameworks': [
                'SEC_guidance', 'CFTC_interpretations', 'FinCEN_requirements',
                'state_money_transmission_laws', 'international_regulations',
                'EU_MiCA', 'UK_crypto_regulations', 'Singapore_PSA',
                'Japan_Payment_Services_Act', 'Canada_CSA_guidance'
            ],
            'compliance_areas': [
                'KYC_AML', 'BSA_reporting', 'OFAC_sanctions', 'tax_implications',
                'securities_law_analysis', 'commodity_determinations',
                'money_transmission_licensing', 'consumer_protection',
                'data_privacy', 'cross_border_compliance'
            ],
            'technical_legal_issues': [
                'smart_contract_enforceability', 'defi_protocols', 'dao_governance',
                'cross_border_transactions', 'custody_requirements',
                'staking_regulations', 'yield_farming_compliance',
                'nft_legal_framework', 'metaverse_jurisdiction'
            ]
        }
    
    def _load_regulatory_frameworks(self) -> Dict[str, Any]:
        """Load comprehensive regulatory frameworks"""
        return {
            'SEC': {
                'guidance_documents': [
                    'Framework for Investment Contract Analysis of Digital Assets',
                    'Statement on Digital Asset Securities Issuance and Trading',
                    'Staff Letter: Engaging on Fund Innovation and Cryptocurrency-related Holdings'
                ],
                'enforcement_actions': [
                    'SEC v. Ripple Labs',
                    'SEC v. Telegram',
                    'SEC v. Kik Interactive'
                ],
                'registration_requirements': [
                    'Securities Act registration',
                    'Exchange Act reporting',
                    'Investment Company Act compliance'
                ]
            },
            'CFTC': {
                'jurisdiction': [
                    'Commodity futures trading',
                    'Spot commodity transactions',
                    'Derivatives regulation'
                ],
                'guidance': [
                    'Virtual Currency Primer',
                    'Customer Advisory on Virtual Currency'
                ]
            },
            'FinCEN': {
                'requirements': [
                    'BSA reporting obligations',
                    'Suspicious Activity Reports (SARs)',
                    'Currency Transaction Reports (CTRs)',
                    'Travel Rule compliance'
                ],
                'guidance': [
                    'Application of FinCEN\'s Regulations to Persons Administering, Exchanging, or Using Virtual Currencies',
                    'Advisory on Illicit Activity Involving Convertible Virtual Currency'
                ]
            }
        }
    
    def _load_compliance_checklists(self) -> Dict[str, List[str]]:
        """Load comprehensive compliance checklists"""
        return {
            'KYC_AML': [
                'Customer identification procedures',
                'Risk-based customer due diligence',
                'Enhanced due diligence for high-risk customers',
                'Ongoing monitoring requirements',
                'Suspicious activity reporting',
                'Record keeping requirements'
            ],
            'BSA_Reporting': [
                'Currency Transaction Reports (CTRs)',
                'Suspicious Activity Reports (SARs)',
                'Foreign Bank Account Reports (FBARs)',
                'Form 8300 reporting',
                'Annual reports to FinCEN'
            ],
            'OFAC_Compliance': [
                'Sanctions screening procedures',
                'Blocked property reporting',
                'Rejected transaction reporting',
                'Compliance program requirements',
                'Training and testing requirements'
            ],
            'Securities_Law': [
                'Registration requirements analysis',
                'Exemption evaluation',
                'Disclosure obligations',
                'Trading compliance',
                'Custody requirements'
            ]
        }
    
    async def analyze_token_classification(self, tokenomics_data: Dict[str, Any]) -> TokenAnalysis:
        """Comprehensive token classification analysis using Howey test and regulatory guidance"""
        
        # Extract token information
        token_name = tokenomics_data.get('name', 'Unknown Token')
        token_description = tokenomics_data.get('description', '')
        token_economics = tokenomics_data.get('economics', {})
        token_utility = tokenomics_data.get('utility', {})
        token_distribution = tokenomics_data.get('distribution', {})
        
        # Perform Howey test analysis
        howey_test_result = self._perform_howey_test_analysis(tokenomics_data)
        
        # Determine token type
        token_type = self._determine_token_type(howey_test_result, tokenomics_data)
        
        # Analyze SEC guidance applicability
        sec_guidance = self._analyze_sec_guidance_applicability(tokenomics_data)
        
        # Identify regulatory requirements
        regulatory_requirements = self._identify_regulatory_requirements(token_type, tokenomics_data)
        
        # Calculate compliance score
        compliance_score = self._calculate_compliance_score(howey_test_result, regulatory_requirements)
        
        # Identify risk factors
        risk_factors = self._identify_risk_factors(tokenomics_data, howey_test_result)
        
        # Generate recommendations
        recommendations = self._generate_token_recommendations(token_type, risk_factors, compliance_score)
        
        return TokenAnalysis(
            token_name=token_name,
            token_type=token_type,
            howey_test_result=howey_test_result,
            sec_guidance_applicable=sec_guidance,
            regulatory_requirements=regulatory_requirements,
            compliance_score=compliance_score,
            risk_factors=risk_factors,
            recommendations=recommendations
        )
    
    def _perform_howey_test_analysis(self, tokenomics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Perform comprehensive Howey test analysis"""
        
        # Howey test elements
        investment_of_money = self._analyze_investment_of_money(tokenomics_data)
        common_enterprise = self._analyze_common_enterprise(tokenomics_data)
        expectation_of_profits = self._analyze_expectation_of_profits(tokenomics_data)
        profits_from_efforts_of_others = self._analyze_profits_from_efforts_of_others(tokenomics_data)
        
        # Calculate Howey test score
        howey_score = sum([
            investment_of_money['score'],
            common_enterprise['score'],
            expectation_of_profits['score'],
            profits_from_efforts_of_others['score']
        ]) / 4.0
        
        # Determine if it's likely a security
        is_likely_security = howey_score >= 0.7
        
        return {
            'investment_of_money': investment_of_money,
            'common_enterprise': common_enterprise,
            'expectation_of_profits': expectation_of_profits,
            'profits_from_efforts_of_others': profits_from_efforts_of_others,
            'overall_score': howey_score,
            'is_likely_security': is_likely_security,
            'confidence_level': self._calculate_confidence_level(howey_score),
            'key_factors': self._identify_key_howey_factors(tokenomics_data)
        }
    
    def _analyze_investment_of_money(self, tokenomics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze investment of money element"""
        factors = {
            'purchase_required': tokenomics_data.get('purchase_required', False),
            'mining_only': tokenomics_data.get('mining_only', False),
            'airdrop_distribution': tokenomics_data.get('airdrop_distribution', False),
            'purchase_price': tokenomics_data.get('purchase_price', 0),
            'fundraising_rounds': tokenomics_data.get('fundraising_rounds', [])
        }
        
        score = 0.0
        reasoning = []
        
        if factors['purchase_required'] and factors['purchase_price'] > 0:
            score += 0.8
            reasoning.append("Direct purchase required with monetary consideration")
        
        if factors['fundraising_rounds']:
            score += 0.6
            reasoning.append("Multiple fundraising rounds indicate investment nature")
        
        if factors['mining_only']:
            score -= 0.4
            reasoning.append("Mining-only distribution reduces investment character")
        
        if factors['airdrop_distribution']:
            score -= 0.2
            reasoning.append("Airdrop distribution reduces investment character")
        
        return {
            'score': max(0.0, min(1.0, score)),
            'reasoning': reasoning,
            'factors': factors
        }
    
    def _analyze_common_enterprise(self, tokenomics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze common enterprise element"""
        factors = {
            'developer_team': tokenomics_data.get('developer_team', {}),
            'project_roadmap': tokenomics_data.get('project_roadmap', {}),
            'ecosystem_development': tokenomics_data.get('ecosystem_development', {}),
            'governance_structure': tokenomics_data.get('governance_structure', {}),
            'centralized_control': tokenomics_data.get('centralized_control', False)
        }
        
        score = 0.0
        reasoning = []
        
        if factors['centralized_control']:
            score += 0.7
            reasoning.append("Centralized control indicates common enterprise")
        
        if factors['developer_team'] and len(factors['developer_team']) > 0:
            score += 0.5
            reasoning.append("Active developer team indicates ongoing enterprise")
        
        if factors['project_roadmap']:
            score += 0.4
            reasoning.append("Project roadmap indicates coordinated development")
        
        if factors['ecosystem_development']:
            score += 0.3
            reasoning.append("Ecosystem development indicates common enterprise")
        
        return {
            'score': max(0.0, min(1.0, score)),
            'reasoning': reasoning,
            'factors': factors
        }
    
    def _analyze_expectation_of_profits(self, tokenomics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze expectation of profits element"""
        factors = {
            'token_economics': tokenomics_data.get('economics', {}),
            'marketing_materials': tokenomics_data.get('marketing_materials', []),
            'utility_focus': tokenomics_data.get('utility_focus', False),
            'profit_sharing': tokenomics_data.get('profit_sharing', False),
            'dividend_like_features': tokenomics_data.get('dividend_like_features', False)
        }
        
        score = 0.0
        reasoning = []
        
        if factors['profit_sharing']:
            score += 0.9
            reasoning.append("Direct profit sharing indicates profit expectation")
        
        if factors['dividend_like_features']:
            score += 0.8
            reasoning.append("Dividend-like features indicate profit expectation")
        
        # Analyze marketing materials for profit promises
        profit_promises = self._analyze_profit_promises(factors['marketing_materials'])
        if profit_promises:
            score += 0.6
            reasoning.append(f"Marketing materials contain profit promises: {profit_promises}")
        
        if factors['utility_focus']:
            score -= 0.3
            reasoning.append("Strong utility focus reduces profit expectation")
        
        return {
            'score': max(0.0, min(1.0, score)),
            'reasoning': reasoning,
            'factors': factors
        }
    
    def _analyze_profits_from_efforts_of_others(self, tokenomics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze profits from efforts of others element"""
        factors = {
            'developer_team': tokenomics_data.get('developer_team', {}),
            'ongoing_development': tokenomics_data.get('ongoing_development', False),
            'passive_investment': tokenomics_data.get('passive_investment', False),
            'management_team': tokenomics_data.get('management_team', {}),
            'ecosystem_development': tokenomics_data.get('ecosystem_development', {})
        }
        
        score = 0.0
        reasoning = []
        
        if factors['ongoing_development']:
            score += 0.8
            reasoning.append("Ongoing development indicates reliance on others' efforts")
        
        if factors['passive_investment']:
            score += 0.7
            reasoning.append("Passive investment nature indicates reliance on others")
        
        if factors['developer_team'] and len(factors['developer_team']) > 0:
            score += 0.6
            reasoning.append("Active developer team indicates reliance on others' efforts")
        
        if factors['management_team']:
            score += 0.5
            reasoning.append("Management team indicates reliance on others' efforts")
        
        return {
            'score': max(0.0, min(1.0, score)),
            'reasoning': reasoning,
            'factors': factors
        }
    
    def _determine_token_type(self, howey_result: Dict[str, Any], tokenomics_data: Dict[str, Any]) -> str:
        """Determine token type based on Howey test and additional factors"""
        
        if howey_result['is_likely_security']:
            return 'security'
        
        # Additional analysis for other token types
        utility_focus = tokenomics_data.get('utility_focus', False)
        payment_use = tokenomics_data.get('payment_use', False)
        governance_rights = tokenomics_data.get('governance_rights', False)
        
        if payment_use and not utility_focus:
            return 'payment_token'
        elif governance_rights and not utility_focus:
            return 'governance_token'
        elif utility_focus:
            return 'utility_token'
        else:
            return 'hybrid_token'
    
    def _analyze_sec_guidance_applicability(self, tokenomics_data: Dict[str, Any]) -> List[str]:
        """Analyze which SEC guidance documents are applicable"""
        applicable_guidance = []
        
        # Framework for Investment Contract Analysis
        if tokenomics_data.get('investment_contract_characteristics', False):
            applicable_guidance.append("Framework for Investment Contract Analysis of Digital Assets")
        
        # Digital Asset Securities Issuance and Trading
        if tokenomics_data.get('trading_platform', False):
            applicable_guidance.append("Statement on Digital Asset Securities Issuance and Trading")
        
        # Fund Innovation and Cryptocurrency-related Holdings
        if tokenomics_data.get('investment_fund', False):
            applicable_guidance.append("Staff Letter: Engaging on Fund Innovation and Cryptocurrency-related Holdings")
        
        return applicable_guidance
    
    def _identify_regulatory_requirements(self, token_type: str, tokenomics_data: Dict[str, Any]) -> List[str]:
        """Identify applicable regulatory requirements"""
        requirements = []
        
        if token_type == 'security':
            requirements.extend([
                'Securities Act registration or exemption',
                'Exchange Act reporting obligations',
                'Investment Company Act compliance',
                'Broker-dealer registration requirements',
                'Investment adviser registration requirements'
            ])
        
        if tokenomics_data.get('money_transmission', False):
            requirements.extend([
                'State money transmission licensing',
                'FinCEN registration as MSB',
                'BSA compliance requirements'
            ])
        
        if tokenomics_data.get('cross_border', False):
            requirements.extend([
                'International regulatory compliance',
                'Cross-border transaction reporting',
                'Foreign jurisdiction licensing'
            ])
        
        return requirements
    
    def _calculate_compliance_score(self, howey_result: Dict[str, Any], requirements: List[str]) -> float:
        """Calculate overall compliance score"""
        base_score = 1.0 - howey_result['overall_score']  # Lower Howey score = higher compliance
        
        # Adjust for number of requirements
        requirement_penalty = min(0.3, len(requirements) * 0.05)
        
        return max(0.0, min(1.0, base_score - requirement_penalty))
    
    def _identify_risk_factors(self, tokenomics_data: Dict[str, Any], howey_result: Dict[str, Any]) -> List[str]:
        """Identify key risk factors"""
        risks = []
        
        if howey_result['is_likely_security']:
            risks.append("High likelihood of being classified as security")
        
        if tokenomics_data.get('unregistered_offering', False):
            risks.append("Potential unregistered securities offering")
        
        if tokenomics_data.get('cross_border', False):
            risks.append("Cross-border regulatory complexity")
        
        if tokenomics_data.get('money_laundering_risk', False):
            risks.append("Money laundering and terrorist financing risks")
        
        return risks
    
    def _generate_token_recommendations(self, token_type: str, risks: List[str], compliance_score: float) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if token_type == 'security':
            recommendations.extend([
                "Consult with securities counsel for registration requirements",
                "Consider available exemptions (Reg D, Reg A, Reg S)",
                "Implement robust disclosure procedures",
                "Establish compliance monitoring systems"
            ])
        
        if compliance_score < 0.7:
            recommendations.append("Conduct comprehensive legal review before launch")
        
        if 'Cross-border regulatory complexity' in risks:
            recommendations.append("Engage local counsel in target jurisdictions")
        
        return recommendations
    
    async def assess_compliance_requirements(self, project_details: Dict[str, Any]) -> ComplianceAssessment:
        """Comprehensive compliance assessment for crypto projects"""
        
        project_name = project_details.get('name', 'Unknown Project')
        
        # KYC/AML assessment
        kyc_aml_requirements = await self._assess_kyc_aml_requirements(project_details)
        
        # BSA reporting obligations
        bsa_reporting = self._assess_bsa_reporting_obligations(project_details)
        
        # OFAC sanctions check
        ofac_check = await self._perform_ofac_sanctions_check(project_details)
        
        # Tax implications
        tax_implications = self._analyze_tax_implications(project_details)
        
        # Securities law analysis
        securities_analysis = await self._analyze_securities_law_compliance(project_details)
        
        # Commodity determinations
        commodity_analysis = self._analyze_commodity_determinations(project_details)
        
        # Calculate overall compliance score
        overall_score = self._calculate_overall_compliance_score([
            kyc_aml_requirements,
            bsa_reporting,
            ofac_check,
            tax_implications,
            securities_analysis,
            commodity_analysis
        ])
        
        # Identify critical risks
        critical_risks = self._identify_critical_risks(project_details, overall_score)
        
        # Generate mitigation strategies
        mitigation_strategies = self._generate_mitigation_strategies(critical_risks, overall_score)
        
        return ComplianceAssessment(
            project_name=project_name,
            kyc_aml_requirements=kyc_aml_requirements,
            bsa_reporting_obligations=bsa_reporting,
            ofac_sanctions_check=ofac_check,
            tax_implications=tax_implications,
            securities_law_analysis=securities_analysis,
            commodity_determinations=commodity_analysis,
            overall_compliance_score=overall_score,
            critical_risks=critical_risks,
            mitigation_strategies=mitigation_strategies
        )
    
    async def _assess_kyc_aml_requirements(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Assess KYC/AML requirements"""
        return {
            'customer_identification_required': True,
            'risk_based_due_diligence': True,
            'enhanced_due_diligence_triggers': [
                'High-risk jurisdictions',
                'Politically exposed persons',
                'High-value transactions',
                'Suspicious activity patterns'
            ],
            'ongoing_monitoring_required': True,
            'suspicious_activity_reporting': True,
            'record_keeping_requirements': '5 years minimum',
            'compliance_program_elements': [
                'Written policies and procedures',
                'Designated compliance officer',
                'Employee training program',
                'Independent testing and audit',
                'Risk assessment procedures'
            ]
        }
    
    def _assess_bsa_reporting_obligations(self, project_details: Dict[str, Any]) -> List[str]:
        """Assess BSA reporting obligations"""
        obligations = []
        
        if project_details.get('msb_registration', False):
            obligations.extend([
                'Currency Transaction Reports (CTRs) for transactions > $10,000',
                'Suspicious Activity Reports (SARs) for suspicious transactions',
                'Annual reports to FinCEN',
                'Registration renewal requirements'
            ])
        
        if project_details.get('cross_border', False):
            obligations.append('Foreign Bank Account Reports (FBARs) if applicable')
        
        return obligations
    
    async def _perform_ofac_sanctions_check(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Perform OFAC sanctions compliance check"""
        return {
            'sanctions_screening_required': True,
            'screening_scope': [
                'Customers and counterparties',
                'Transaction parties',
                'Beneficial owners',
                'Geographic locations'
            ],
            'blocked_property_reporting': True,
            'rejected_transaction_reporting': True,
            'compliance_program_requirements': [
                'Sanctions screening procedures',
                'Blocking and rejection procedures',
                'Reporting procedures',
                'Training and testing requirements'
            ]
        }
    
    def _analyze_tax_implications(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze tax implications"""
        return {
            'tax_classification': 'Property for tax purposes',
            'capital_gains_treatment': True,
            'mining_taxation': 'Ordinary income for mining rewards',
            'staking_taxation': 'Ordinary income for staking rewards',
            'reporting_requirements': [
                'Form 8949 for capital gains/losses',
                'Schedule C for mining/staking income',
                'Foreign account reporting if applicable'
            ],
            'record_keeping_requirements': 'Detailed transaction records required'
        }
    
    async def _analyze_securities_law_compliance(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze securities law compliance"""
        return {
            'registration_analysis': 'Required unless exemption available',
            'available_exemptions': [
                'Regulation D (private placements)',
                'Regulation A (small public offerings)',
                'Regulation S (offshore offerings)',
                'Intrastate offerings'
            ],
            'disclosure_obligations': [
                'Material information disclosure',
                'Risk factor disclosure',
                'Financial information disclosure',
                'Ongoing reporting requirements'
            ],
            'trading_compliance': [
                'Exchange registration requirements',
                'Broker-dealer registration',
                'Market manipulation prevention',
                'Insider trading prevention'
            ]
        }
    
    def _analyze_commodity_determinations(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze commodity determinations"""
        return {
            'cftc_jurisdiction': 'Applies to futures and derivatives trading',
            'spot_trading_regulation': 'Limited CFTC jurisdiction',
            'derivatives_regulation': [
                'Futures contract regulation',
                'Options trading regulation',
                'Swap regulation',
                'Leveraged trading regulation'
            ],
            'exchange_registration': 'Required for derivatives trading platforms',
            'clearing_requirements': 'May apply to certain derivatives'
        }
    
    def _calculate_overall_compliance_score(self, assessments: List[Dict[str, Any]]) -> float:
        """Calculate overall compliance score"""
        # Simplified scoring - in practice, this would be more sophisticated
        base_score = 0.8
        
        # Adjust based on complexity and risk factors
        complexity_penalty = 0.1
        risk_penalty = 0.05
        
        return max(0.0, min(1.0, base_score - complexity_penalty - risk_penalty))
    
    def _identify_critical_risks(self, project_details: Dict[str, Any], compliance_score: float) -> List[str]:
        """Identify critical compliance risks"""
        risks = []
        
        if compliance_score < 0.7:
            risks.append("High compliance risk - comprehensive review required")
        
        if project_details.get('cross_border', False):
            risks.append("Cross-border regulatory complexity")
        
        if project_details.get('high_value_transactions', False):
            risks.append("Enhanced AML/KYC requirements for high-value transactions")
        
        return risks
    
    def _generate_mitigation_strategies(self, risks: List[str], compliance_score: float) -> List[str]:
        """Generate risk mitigation strategies"""
        strategies = []
        
        if compliance_score < 0.7:
            strategies.extend([
                "Engage specialized crypto legal counsel",
                "Implement comprehensive compliance program",
                "Conduct regular compliance audits",
                "Establish compliance monitoring systems"
            ])
        
        if 'Cross-border regulatory complexity' in risks:
            strategies.extend([
                "Engage local counsel in target jurisdictions",
                "Implement jurisdiction-specific compliance procedures",
                "Monitor regulatory developments in target markets"
            ])
        
        return strategies
    
    def _calculate_confidence_level(self, howey_score: float) -> str:
        """Calculate confidence level in Howey test analysis"""
        if howey_score >= 0.8:
            return "High"
        elif howey_score >= 0.6:
            return "Medium"
        else:
            return "Low"
    
    def _identify_key_howey_factors(self, tokenomics_data: Dict[str, Any]) -> List[str]:
        """Identify key factors influencing Howey test analysis"""
        factors = []
        
        if tokenomics_data.get('investment_contract_characteristics', False):
            factors.append("Investment contract characteristics present")
        
        if tokenomics_data.get('profit_sharing', False):
            factors.append("Profit sharing mechanisms")
        
        if tokenomics_data.get('centralized_control', False):
            factors.append("Centralized control structure")
        
        return factors
    
    def _analyze_profit_promises(self, marketing_materials: List[str]) -> List[str]:
        """Analyze marketing materials for profit promises"""
        profit_promises = []
        
        for material in marketing_materials:
            if any(phrase in material.lower() for phrase in ['profit', 'return', 'investment', 'earn']):
                profit_promises.append(material)
        
        return profit_promises 