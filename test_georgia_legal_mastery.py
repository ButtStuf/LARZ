#!/usr/bin/env python3
"""
Comprehensive Test Suite for Georgia Legal Mastery System
Tests all components and functionality of the Georgia Super Lawyer AI system
"""

import asyncio
import unittest
import json
import logging
from typing import Dict, List, Any
from datetime import datetime
import sys
import os

# Add the current directory to the path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure test logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('test_georgia_legal_mastery.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class TestGeorgiaLegalMasterySystem(unittest.TestCase):
    """Comprehensive test suite for Georgia Legal Mastery System"""
    
    def setUp(self):
        """Set up test environment"""
        self.test_start_time = datetime.now()
        logger.info("Setting up Georgia Legal Mastery System tests")
        
        # Test configuration
        self.test_config = {
            'test_environment': 'development',
            'test_jurisdiction': 'Fulton County, Georgia',
            'test_practice_area': 'business_law',
            'test_timeout': 30,  # seconds
            'test_retries': 3
        }
        
        # Test data
        self.test_requests = self.load_test_requests()
        
    def tearDown(self):
        """Clean up after tests"""
        test_duration = datetime.now() - self.test_start_time
        logger.info(f"Test suite completed in {test_duration}")
    
    def load_test_requests(self) -> Dict[str, Any]:
        """Load test requests for different scenarios"""
        return {
            'contract_review': {
                'type': 'contract_review',
                'practice_area': 'business_law',
                'jurisdiction': 'Fulton County, Georgia',
                'client_objectives': ['contract_analysis', 'risk_assessment'],
                'urgency': 'normal',
                'contract_text': 'This is a sample contract for testing purposes.'
            },
            'real_estate_analysis': {
                'type': 'real_estate_analysis',
                'practice_area': 'real_estate_law',
                'jurisdiction': 'Cobb County, Georgia',
                'transaction_type': 'residential_purchase',
                'property_details': {
                    'address': '123 Main St, Marietta, GA',
                    'property_type': 'single_family',
                    'purchase_price': 450000
                },
                'client_role': 'buyer'
            },
            'litigation_strategy': {
                'type': 'litigation_strategy',
                'practice_area': 'civil_litigation',
                'jurisdiction': 'Gwinnett County, Georgia',
                'case_type': 'breach_of_contract',
                'client_role': 'plaintiff',
                'damages_sought': 100000,
                'key_facts': 'Sample facts for litigation strategy testing.'
            },
            'criminal_defense': {
                'type': 'criminal_defense',
                'practice_area': 'criminal_law',
                'jurisdiction': 'DeKalb County, Georgia',
                'charge_type': 'felony',
                'client_role': 'defendant',
                'case_facts': 'Sample criminal case facts for testing.'
            },
            'regulatory_compliance': {
                'type': 'regulatory_compliance',
                'practice_area': 'regulatory_law',
                'jurisdiction': 'Georgia State',
                'industry': 'healthcare',
                'compliance_requirements': ['HIPAA', 'Georgia Medical Board'],
                'client_objectives': ['compliance_audit', 'risk_assessment']
            }
        }
    
    async def test_system_initialization(self):
        """Test complete system initialization"""
        logger.info("Testing system initialization")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            # Initialize system
            georgia_ai = GeorgiaSuperLawyerAI()
            init_result = await georgia_ai.initialize_system()
            
            # Validate initialization
            self.assertEqual(init_result['status'], 'success')
            self.assertTrue(georgia_ai.system_initialized)
            self.assertTrue(georgia_ai.georgia_knowledge_loaded)
            self.assertTrue(georgia_ai.continuous_learning_active)
            
            logger.info("System initialization test passed")
            
        except Exception as e:
            logger.error(f"System initialization test failed: {str(e)}")
            self.fail(f"System initialization failed: {str(e)}")
    
    async def test_georgia_legal_authority(self):
        """Test Georgia legal authority system"""
        logger.info("Testing Georgia legal authority system")
        
        try:
            from georgia_law.georgia_legal_authority import GeorgiaLegalAuthority
            
            authority = GeorgiaLegalAuthority()
            
            # Test legal hierarchy establishment
            await authority.establish_georgia_legal_hierarchy()
            self.assertTrue(authority.is_loaded())
            
            # Test court circuit mapping
            await authority.map_superior_court_circuits()
            
            # Validate authority data
            statutes_count = authority.get_statutes_count()
            case_law_count = authority.get_case_law_count()
            
            self.assertGreater(statutes_count, 0)
            self.assertGreater(case_law_count, 0)
            
            logger.info("Georgia legal authority test passed")
            
        except Exception as e:
            logger.error(f"Georgia legal authority test failed: {str(e)}")
            self.fail(f"Georgia legal authority test failed: {str(e)}")
    
    async def test_regulatory_framework(self):
        """Test Georgia regulatory framework"""
        logger.info("Testing Georgia regulatory framework")
        
        try:
            from georgia_law.georgia_regulatory_framework import GeorgiaRegulatoryFramework
            
            framework = GeorgiaRegulatoryFramework()
            
            # Test agency cataloging
            await framework.catalog_georgia_agencies()
            
            # Validate framework data
            regulations_count = framework.get_regulations_count()
            self.assertGreater(regulations_count, 0)
            
            logger.info("Georgia regulatory framework test passed")
            
        except Exception as e:
            logger.error(f"Georgia regulatory framework test failed: {str(e)}")
            self.fail(f"Georgia regulatory framework test failed: {str(e)}")
    
    async def test_real_estate_law(self):
        """Test Georgia real estate law system"""
        logger.info("Testing Georgia real estate law system")
        
        try:
            from georgia_law.georgia_real_estate_law import GeorgiaRealEstateLaw
            
            real_estate = GeorgiaRealEstateLaw()
            
            # Test property law establishment
            await real_estate.establish_georgia_property_law()
            
            # Test procedure mapping
            await real_estate.map_georgia_real_estate_procedures()
            
            # Validate real estate data
            self.assertTrue(real_estate.is_loaded())
            
            logger.info("Georgia real estate law test passed")
            
        except Exception as e:
            logger.error(f"Georgia real estate law test failed: {str(e)}")
            self.fail(f"Georgia real estate law test failed: {str(e)}")
    
    async def test_business_law(self):
        """Test Georgia business law system"""
        logger.info("Testing Georgia business law system")
        
        try:
            from georgia_law.georgia_business_law import GeorgiaBusinessLaw
            
            business_law = GeorgiaBusinessLaw()
            
            # Test corporate law establishment
            await business_law.establish_georgia_corporate_law()
            
            # Test business taxation
            await business_law.establish_georgia_business_taxation()
            
            # Validate business law data
            self.assertTrue(business_law.is_loaded())
            
            logger.info("Georgia business law test passed")
            
        except Exception as e:
            logger.error(f"Georgia business law test failed: {str(e)}")
            self.fail(f"Georgia business law test failed: {str(e)}")
    
    async def test_criminal_law(self):
        """Test Georgia criminal law system"""
        logger.info("Testing Georgia criminal law system")
        
        try:
            from georgia_law.georgia_criminal_law import GeorgiaCriminalLaw
            
            criminal_law = GeorgiaCriminalLaw()
            
            # Test criminal code establishment
            await criminal_law.establish_georgia_criminal_code()
            
            # Test criminal procedure
            await criminal_law.establish_criminal_procedure()
            
            # Validate criminal law data
            self.assertTrue(criminal_law.is_loaded())
            
            logger.info("Georgia criminal law test passed")
            
        except Exception as e:
            logger.error(f"Georgia criminal law test failed: {str(e)}")
            self.fail(f"Georgia criminal law test failed: {str(e)}")
    
    async def test_civil_litigation(self):
        """Test Georgia civil litigation system"""
        logger.info("Testing Georgia civil litigation system")
        
        try:
            from georgia_law.georgia_civil_litigation import GeorgiaCivilLitigation
            
            civil_litigation = GeorgiaCivilLitigation()
            
            # Test civil procedure establishment
            await civil_litigation.establish_georgia_civil_procedure()
            
            # Test damages framework
            await civil_litigation.establish_damages_framework()
            
            # Validate civil litigation data
            self.assertTrue(civil_litigation.is_loaded())
            
            logger.info("Georgia civil litigation test passed")
            
        except Exception as e:
            logger.error(f"Georgia civil litigation test failed: {str(e)}")
            self.fail(f"Georgia civil litigation test failed: {str(e)}")
    
    async def test_document_templates(self):
        """Test Georgia document templates"""
        logger.info("Testing Georgia document templates")
        
        try:
            from georgia_law.georgia_document_templates import GeorgiaDocumentTemplates
            
            document_library = GeorgiaDocumentTemplates()
            
            # Test real estate templates
            await document_library.create_real_estate_templates()
            
            # Test business templates
            await document_library.create_business_templates()
            
            # Validate template data
            templates_count = document_library.get_templates_count()
            self.assertGreater(templates_count, 0)
            
            logger.info("Georgia document templates test passed")
            
        except Exception as e:
            logger.error(f"Georgia document templates test failed: {str(e)}")
            self.fail(f"Georgia document templates test failed: {str(e)}")
    
    async def test_court_integration(self):
        """Test Georgia court system integration"""
        logger.info("Testing Georgia court system integration")
        
        try:
            from georgia_law.georgia_court_integration import GeorgiaCourtSystemIntegration
            
            court_integration = GeorgiaCourtSystemIntegration()
            
            # Test e-filing system mapping
            await court_integration.map_georgia_efiling_systems()
            
            # Test local court rules cataloging
            await court_integration.catalog_local_court_rules()
            
            # Validate court integration data
            court_rules_count = court_integration.get_court_rules_count()
            self.assertGreater(court_rules_count, 0)
            
            logger.info("Georgia court integration test passed")
            
        except Exception as e:
            logger.error(f"Georgia court integration test failed: {str(e)}")
            self.fail(f"Georgia court integration test failed: {str(e)}")
    
    async def test_legal_monitoring(self):
        """Test Georgia legal development monitoring"""
        logger.info("Testing Georgia legal development monitoring")
        
        try:
            from georgia_law.georgia_legal_monitoring import GeorgiaLegalDevelopmentTracker
            
            legal_monitor = GeorgiaLegalDevelopmentTracker()
            
            # Test legal development monitoring
            await legal_monitor.start_monitoring()
            
            # Test legislative session tracking
            await legal_monitor.track_legislative_session()
            
            # Validate monitoring system
            self.assertTrue(legal_monitor.is_active())
            
            logger.info("Georgia legal monitoring test passed")
            
        except Exception as e:
            logger.error(f"Georgia legal monitoring test failed: {str(e)}")
            self.fail(f"Georgia legal monitoring test failed: {str(e)}")
    
    async def test_performance_optimization(self):
        """Test Georgia legal practice optimization"""
        logger.info("Testing Georgia legal practice optimization")
        
        try:
            from georgia_law.georgia_performance_optimization import GeorgiaLegalPracticeOptimizer
            
            practice_optimizer = GeorgiaLegalPracticeOptimizer()
            
            # Test practice optimization
            await practice_optimizer.initialize_optimization()
            
            # Test judge preference analysis
            test_case_params = {
                'jurisdiction': 'Fulton County',
                'practice_area': 'civil_litigation',
                'case_type': 'contract_dispute'
            }
            await practice_optimizer.analyze_judge_preferences(test_case_params)
            
            # Validate optimization system
            self.assertTrue(practice_optimizer.is_active())
            
            logger.info("Georgia performance optimization test passed")
            
        except Exception as e:
            logger.error(f"Georgia performance optimization test failed: {str(e)}")
            self.fail(f"Georgia performance optimization test failed: {str(e)}")
    
    async def test_legal_request_processing(self):
        """Test legal request processing for all practice areas"""
        logger.info("Testing legal request processing")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            georgia_ai = GeorgiaSuperLawyerAI()
            await georgia_ai.initialize_system()
            
            # Test each type of legal request
            for request_type, request_data in self.test_requests.items():
                logger.info(f"Testing {request_type} request processing")
                
                result = await georgia_ai.process_legal_request(request_data)
                
                # Validate request processing
                self.assertEqual(result['status'], 'success')
                self.assertIn('request_analysis', result)
                self.assertIn('georgia_analysis', result)
                self.assertIn('legal_strategy', result)
                self.assertIn('execution_results', result)
                self.assertIn('validation_results', result)
                self.assertIn('deliverables', result)
                self.assertIn('georgia_specific_insights', result)
                
                logger.info(f"{request_type} request processing test passed")
            
            logger.info("All legal request processing tests passed")
            
        except Exception as e:
            logger.error(f"Legal request processing test failed: {str(e)}")
            self.fail(f"Legal request processing test failed: {str(e)}")
    
    async def test_system_status_and_metrics(self):
        """Test system status and performance metrics"""
        logger.info("Testing system status and metrics")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            georgia_ai = GeorgiaSuperLawyerAI()
            await georgia_ai.initialize_system()
            
            # Test system status
            status = await georgia_ai.get_system_status()
            
            self.assertTrue(status['system_initialized'])
            self.assertTrue(status['georgia_knowledge_loaded'])
            self.assertTrue(status['continuous_learning_active'])
            self.assertIn('loaded_components', status)
            self.assertIn('georgia_knowledge_status', status)
            self.assertIn('system_performance', status)
            
            # Test performance metrics
            metrics = await georgia_ai.get_system_performance_metrics()
            
            self.assertIn('response_time_average', metrics)
            self.assertIn('accuracy_rate', metrics)
            self.assertIn('client_satisfaction_score', metrics)
            self.assertIn('georgia_knowledge_coverage', metrics)
            self.assertIn('learning_effectiveness', metrics)
            
            logger.info("System status and metrics test passed")
            
        except Exception as e:
            logger.error(f"System status and metrics test failed: {str(e)}")
            self.fail(f"System status and metrics test failed: {str(e)}")
    
    async def test_georgia_knowledge_coverage(self):
        """Test Georgia knowledge coverage"""
        logger.info("Testing Georgia knowledge coverage")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            georgia_ai = GeorgiaSuperLawyerAI()
            await georgia_ai.initialize_system()
            
            # Test practice areas coverage
            practice_areas = georgia_ai.get_practice_areas_covered()
            expected_practice_areas = [
                'Real Estate Law', 'Business & Corporate Law', 'Criminal Law',
                'Civil Litigation', 'Family Law', 'Estate Planning',
                'Employment Law', 'Intellectual Property', 'Tax Law',
                'Regulatory Compliance'
            ]
            
            for area in expected_practice_areas:
                self.assertIn(area, practice_areas)
            
            # Test Georgia counties coverage
            counties = georgia_ai.get_georgia_counties_covered()
            expected_major_counties = ['Fulton', 'Cobb', 'Gwinnett', 'DeKalb', 'Clayton', 'Chatham']
            
            for county in expected_major_counties:
                self.assertIn(county, counties)
            
            # Test knowledge status
            knowledge_status = georgia_ai.get_georgia_knowledge_status()
            
            self.assertGreater(knowledge_status['statutes_loaded'], 0)
            self.assertGreater(knowledge_status['case_law_loaded'], 0)
            self.assertGreater(knowledge_status['regulations_loaded'], 0)
            self.assertGreater(knowledge_status['court_rules_loaded'], 0)
            self.assertGreater(knowledge_status['document_templates_loaded'], 0)
            
            logger.info("Georgia knowledge coverage test passed")
            
        except Exception as e:
            logger.error(f"Georgia knowledge coverage test failed: {str(e)}")
            self.fail(f"Georgia knowledge coverage test failed: {str(e)}")
    
    async def test_continuous_learning(self):
        """Test continuous learning capabilities"""
        logger.info("Testing continuous learning capabilities")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            georgia_ai = GeorgiaSuperLawyerAI()
            await georgia_ai.initialize_system()
            
            # Test learning system initialization
            self.assertTrue(georgia_ai.continuous_learning_active)
            
            # Test learning system update
            test_request = self.test_requests['contract_review']
            test_execution_results = {'research': {}, 'documents': {}}
            test_deliverables = {'executive_summary': '', 'recommendations': []}
            
            await georgia_ai.update_learning_system(
                test_request, test_execution_results, test_deliverables
            )
            
            logger.info("Continuous learning test passed")
            
        except Exception as e:
            logger.error(f"Continuous learning test failed: {str(e)}")
            self.fail(f"Continuous learning test failed: {str(e)}")
    
    async def test_error_handling(self):
        """Test error handling and recovery"""
        logger.info("Testing error handling and recovery")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            georgia_ai = GeorgiaSuperLawyerAI()
            
            # Test invalid request handling
            invalid_request = {
                'type': 'invalid_type',
                'practice_area': 'invalid_area',
                'jurisdiction': 'invalid_jurisdiction'
            }
            
            result = await georgia_ai.process_legal_request(invalid_request)
            
            # Should handle gracefully
            self.assertIn('status', result)
            self.assertIn('message', result)
            
            logger.info("Error handling test passed")
            
        except Exception as e:
            logger.error(f"Error handling test failed: {str(e)}")
            self.fail(f"Error handling test failed: {str(e)}")
    
    async def test_performance_benchmarks(self):
        """Test performance benchmarks"""
        logger.info("Testing performance benchmarks")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            import time
            
            georgia_ai = GeorgiaSuperLawyerAI()
            await georgia_ai.initialize_system()
            
            # Test response time
            start_time = time.time()
            
            test_request = self.test_requests['contract_review']
            result = await georgia_ai.process_legal_request(test_request)
            
            end_time = time.time()
            response_time = end_time - start_time
            
            # Response time should be under 2 seconds for standard queries
            self.assertLess(response_time, 2.0)
            
            # Test accuracy (should be successful)
            self.assertEqual(result['status'], 'success')
            
            logger.info(f"Performance benchmark test passed - Response time: {response_time:.2f}s")
            
        except Exception as e:
            logger.error(f"Performance benchmark test failed: {str(e)}")
            self.fail(f"Performance benchmark test failed: {str(e)}")

class TestGeorgiaLegalMasteryIntegration(unittest.TestCase):
    """Integration tests for Georgia Legal Mastery System"""
    
    async def test_full_workflow_integration(self):
        """Test complete workflow integration"""
        logger.info("Testing full workflow integration")
        
        try:
            from lawyergamastery import GeorgiaSuperLawyerAI
            
            georgia_ai = GeorgiaSuperLawyerAI()
            
            # Complete system initialization
            init_result = await georgia_ai.initialize_system()
            self.assertEqual(init_result['status'], 'success')
            
            # Process multiple requests
            test_requests = [
                {
                    'type': 'contract_review',
                    'practice_area': 'business_law',
                    'jurisdiction': 'Fulton County, Georgia',
                    'client_objectives': ['contract_analysis', 'risk_assessment']
                },
                {
                    'type': 'real_estate_analysis',
                    'practice_area': 'real_estate_law',
                    'jurisdiction': 'Cobb County, Georgia',
                    'transaction_type': 'residential_purchase'
                }
            ]
            
            for request in test_requests:
                result = await georgia_ai.process_legal_request(request)
                self.assertEqual(result['status'], 'success')
            
            # Verify system status
            status = await georgia_ai.get_system_status()
            self.assertTrue(status['system_initialized'])
            
            logger.info("Full workflow integration test passed")
            
        except Exception as e:
            logger.error(f"Full workflow integration test failed: {str(e)}")
            self.fail(f"Full workflow integration test failed: {str(e)}")

# Test runner
async def run_all_tests():
    """Run all tests for the Georgia Legal Mastery System"""
    logger.info("Starting comprehensive test suite for Georgia Legal Mastery System")
    
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add unit tests
    test_suite.addTest(unittest.makeSuite(TestGeorgiaLegalMasterySystem))
    test_suite.addTest(unittest.makeSuite(TestGeorgiaLegalMasteryIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Generate test report
    test_report = {
        'test_start_time': datetime.now().isoformat(),
        'tests_run': result.testsRun,
        'tests_failed': len(result.failures),
        'tests_errored': len(result.errors),
        'tests_passed': result.testsRun - len(result.failures) - len(result.errors),
        'success_rate': (result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100 if result.testsRun > 0 else 0,
        'failures': [str(failure) for failure in result.failures],
        'errors': [str(error) for error in result.errors]
    }
    
    # Save test report
    with open('test_report.json', 'w') as f:
        json.dump(test_report, f, indent=2)
    
    # Print summary
    logger.info(f"Test suite completed:")
    logger.info(f"  Tests run: {test_report['tests_run']}")
    logger.info(f"  Tests passed: {test_report['tests_passed']}")
    logger.info(f"  Tests failed: {test_report['tests_failed']}")
    logger.info(f"  Tests errored: {test_report['tests_errored']}")
    logger.info(f"  Success rate: {test_report['success_rate']:.2f}%")
    
    if test_report['tests_failed'] > 0 or test_report['tests_errored'] > 0:
        logger.error("Some tests failed. Check test_report.json for details.")
        return False
    else:
        logger.info("All tests passed successfully!")
        return True

# Main execution
if __name__ == "__main__":
    # Run all tests
    success = asyncio.run(run_all_tests())
    
    if success:
        print("\n🎉 All Georgia Legal Mastery System tests passed!")
        print("✅ System is ready for deployment")
    else:
        print("\n❌ Some tests failed. Please review the test report.")
        sys.exit(1) 