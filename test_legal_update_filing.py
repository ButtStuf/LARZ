#!/usr/bin/env python3
"""
Test Script for Legal Update and Filing Systems
Demonstrates the automated legal update and filing capabilities
"""

import asyncio
import logging
from datetime import datetime
from lawyergamastery import GeorgiaSuperLawyerAI

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def test_legal_update_systems():
    """Test the legal update systems"""
    logger.info("Testing Legal Update Systems")
    
    try:
        # Initialize the system
        georgia_ai = GeorgiaSuperLawyerAI()
        init_result = await georgia_ai.initialize_system()
        
        if init_result['status'] == 'success':
            logger.info("✅ System initialized successfully")
            
            # Test legal update engine
            logger.info("Testing Legal Update Engine...")
            update_engine = georgia_ai.legal_update_engine
            
            # Test monitoring capabilities
            legislative_result = await update_engine.monitor_georgia_legislative_changes()
            logger.info(f"✅ Legislative monitoring: {legislative_result['status']}")
            
            case_law_result = await update_engine.monitor_georgia_case_law_updates()
            logger.info(f"✅ Case law monitoring: {case_law_result['status']}")
            
            regulatory_result = await update_engine.monitor_georgia_regulatory_changes()
            logger.info(f"✅ Regulatory monitoring: {regulatory_result['status']}")
            
            # Test change detection
            logger.info("Testing Change Detection System...")
            change_detector = georgia_ai.change_detector
            detection_result = await change_detector.detect_and_classify_changes({})
            logger.info(f"✅ Change detection: {detection_result['status']}")
            
            # Test knowledge integration
            logger.info("Testing Knowledge Integration...")
            knowledge_integrator = georgia_ai.knowledge_integrator
            integration_result = await knowledge_integrator.integrate_validated_updates({})
            logger.info(f"✅ Knowledge integration: {integration_result['status']}")
            
            # Test compliance monitoring
            logger.info("Testing Compliance Monitoring...")
            compliance_monitor = georgia_ai.compliance_monitor
            compliance_result = await compliance_monitor.check_statutory_compliance()
            logger.info(f"✅ Compliance monitoring: {compliance_result['status']}")
            
        else:
            logger.error(f"❌ System initialization failed: {init_result['message']}")
            
    except Exception as e:
        logger.error(f"❌ Error testing legal update systems: {str(e)}")

async def test_filing_systems():
    """Test the filing systems"""
    logger.info("Testing Filing Systems")
    
    try:
        # Initialize the system
        georgia_ai = GeorgiaSuperLawyerAI()
        init_result = await georgia_ai.initialize_system()
        
        if init_result['status'] == 'success':
            logger.info("✅ System initialized successfully")
            
            # Test Georgia recording systems integration
            logger.info("Testing Georgia Recording Systems Integration...")
            recording_systems = georgia_ai.georgia_recording_systems
            
            # Check county systems
            county_count = len(recording_systems.county_systems)
            logger.info(f"✅ County recording systems mapped: {county_count}")
            
            # Check state systems
            state_count = len(recording_systems.state_systems)
            logger.info(f"✅ State court systems mapped: {state_count}")
            
            # Test filing credentials
            logger.info("Testing Filing Credentials...")
            filing_credentials = georgia_ai.georgia_filing_credentials
            credential_status = filing_credentials.credential_status
            logger.info(f"✅ Credential status: {credential_status['overall_status']}")
            
            # Test automated filing workflow
            logger.info("Testing Automated Filing Workflow...")
            filing_workflow = georgia_ai.georgia_filing_workflow
            
            # Test filing request validation
            test_filing_request = {
                'document_type': 'deed',
                'jurisdiction': 'Fulton County, Georgia',
                'filing_party': 'Test Attorney',
                'document_content': 'This is a test deed document.',
                'attachments': [],
                'filing_fee_payment': 'credit_card',
                'priority': 'normal'
            }
            
            validation_result = await filing_workflow.validate_filing_request(test_filing_request)
            logger.info(f"✅ Filing request validation: {validation_result['valid']}")
            
            if validation_result['valid']:
                # Test document preparation
                logger.info("Testing Document Preparation...")
                preparation_result = await filing_workflow.prepare_document_for_filing(test_filing_request)
                logger.info(f"✅ Document preparation: {preparation_result['success']}")
                
                # Test automated filing (simulated)
                logger.info("Testing Automated Filing...")
                filing_result = await georgia_ai.execute_automated_filing(test_filing_request)
                logger.info(f"✅ Automated filing: {filing_result['status']}")
                
                if filing_result['status'] == 'success':
                    logger.info(f"   Filing ID: {filing_result['filing_result']['filing_id']}")
                    logger.info(f"   Status: {filing_result['filing_result']['status']}")
                    logger.info(f"   Confirmation: {filing_result['filing_result']['confirmation_number']}")
            
        else:
            logger.error(f"❌ System initialization failed: {init_result['message']}")
            
    except Exception as e:
        logger.error(f"❌ Error testing filing systems: {str(e)}")

async def test_system_integration():
    """Test the complete system integration"""
    logger.info("Testing Complete System Integration")
    
    try:
        # Initialize the system
        georgia_ai = GeorgiaSuperLawyerAI()
        init_result = await georgia_ai.initialize_system()
        
        if init_result['status'] == 'success':
            logger.info("✅ System initialized successfully")
            
            # Get system status
            system_status = await georgia_ai.get_system_status()
            logger.info("System Status:")
            logger.info(f"  - System Initialized: {system_status['system_initialized']}")
            logger.info(f"  - Georgia Knowledge Loaded: {system_status['georgia_knowledge_loaded']}")
            logger.info(f"  - Continuous Learning Active: {system_status['continuous_learning_active']}")
            logger.info(f"  - Legal Updates Active: {system_status['legal_updates_active']}")
            logger.info(f"  - Filing System Active: {system_status['filing_system_active']}")
            
            # Get loaded components
            loaded_components = georgia_ai.get_loaded_components()
            logger.info("Loaded Components:")
            for component, loaded in loaded_components.items():
                status = "✅" if loaded else "❌"
                logger.info(f"  - {component}: {status}")
            
            # Get Georgia knowledge status
            knowledge_status = georgia_ai.get_georgia_knowledge_status()
            logger.info("Georgia Knowledge Status:")
            logger.info(f"  - Practice Areas Covered: {len(knowledge_status['practice_areas_covered'])}")
            logger.info(f"  - Georgia Counties Covered: {len(knowledge_status['georgia_counties_covered'])}")
            
            # Test a complete legal request with filing
            logger.info("Testing Complete Legal Request with Filing...")
            
            legal_request = {
                'type': 'real_estate_transaction',
                'practice_area': 'real_estate_law',
                'jurisdiction': 'Fulton County, Georgia',
                'client_objectives': ['property_purchase', 'title_analysis', 'document_filing'],
                'urgency': 'normal',
                'property_details': {
                    'address': '123 Main St, Atlanta, GA',
                    'property_type': 'single_family',
                    'purchase_price': 500000
                }
            }
            
            # Process legal request
            legal_result = await georgia_ai.process_legal_request(legal_request)
            logger.info(f"✅ Legal request processing: {legal_result['status']}")
            
            if legal_result['status'] == 'success':
                # Test automated filing for the generated documents
                if 'legal_documents' in legal_result['deliverables']:
                    for doc_type, document in legal_result['deliverables']['legal_documents'].items():
                        if doc_type in ['deed', 'mortgage', 'contract']:
                            filing_request = {
                                'document_type': doc_type,
                                'jurisdiction': 'Fulton County, Georgia',
                                'filing_party': 'Test Attorney',
                                'document_content': document,
                                'attachments': [],
                                'filing_fee_payment': 'credit_card',
                                'priority': 'normal'
                            }
                            
                            filing_result = await georgia_ai.execute_automated_filing(filing_request)
                            logger.info(f"✅ Automated filing for {doc_type}: {filing_result['status']}")
            
        else:
            logger.error(f"❌ System initialization failed: {init_result['message']}")
            
    except Exception as e:
        logger.error(f"❌ Error testing system integration: {str(e)}")

async def main():
    """Main test function"""
    logger.info("🚀 Starting Georgia Legal Mastery System Tests")
    logger.info("=" * 60)
    
    # Test 1: Legal Update Systems
    logger.info("\n📋 Test 1: Legal Update Systems")
    logger.info("-" * 40)
    await test_legal_update_systems()
    
    # Test 2: Filing Systems
    logger.info("\n📋 Test 2: Filing Systems")
    logger.info("-" * 40)
    await test_filing_systems()
    
    # Test 3: Complete System Integration
    logger.info("\n📋 Test 3: Complete System Integration")
    logger.info("-" * 40)
    await test_system_integration()
    
    logger.info("\n" + "=" * 60)
    logger.info("✅ All tests completed!")

if __name__ == "__main__":
    asyncio.run(main()) 