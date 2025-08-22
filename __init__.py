"""
RIPITUP Legal Module - SuperLawyer AI System
Comprehensive legal AI agent with multi-domain expertise
"""

from .crypto_legal_module import CryptoLegalModule
from .real_estate_legal_module import RealEstateLegalModule
from .business_finance_legal_module import BusinessFinanceLegalModule
from .ip_patent_legal_module import IPPatentLegalModule
from .document_generation_engine import DocumentGenerationEngine
from .legal_ethics_engine import LegalEthicsEngine
from .compliance_validation_engine import ComplianceValidationEngine
from .creative_financing_engine import CreativeFinancingEngine
from .underwriting_legal_engine import UnderwritingLegalEngine

__all__ = [
    'CryptoLegalModule',
    'RealEstateLegalModule', 
    'BusinessFinanceLegalModule',
    'IPPatentLegalModule',
    'DocumentGenerationEngine',
    'LegalEthicsEngine',
    'ComplianceValidationEngine',
    'CreativeFinancingEngine',
    'UnderwritingLegalEngine'
] 