#!/usr/bin/env python3
"""
Test script for agent intelligence - verifying correct question classification
"""

import asyncio
import sys
import os

# Add the current directory to the path so we can import the session manager
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ripitup_session_manager import RIPITUPSessionManager

async def test_agent_intelligence():
    """Test that agents correctly identify and respond to non-domain questions"""
    print("🧠 Testing Agent Intelligence - Question Classification")
    print("=" * 60)
    
    # Create session manager instance
    session_manager = RIPITUPSessionManager()
    
    # Test questions that should be identified as non-domain
    test_questions = [
        "what is the capital of france?",
        "who is the president of the united states?",
        "what is the population of tokyo?",
        "how many planets are in our solar system?",
        "what is the largest ocean on earth?",
        "who wrote romeo and juliet?",
        "what year did world war 2 end?",
        "what is the chemical symbol for gold?"
    ]
    
    # Test each agent with these questions
    agents = ['rubes', 'axel', 'larz']
    
    for agent in agents:
        print(f"\n🤖 Testing {agent.upper()} agent:")
        print("-" * 40)
        
        for question in test_questions:
            print(f"\nQuestion: {question}")
            
            try:
                # Test the question classification
                if agent == 'larz':
                    is_non_domain = session_manager._is_non_legal_question(question)
                elif agent == 'rubes':
                    is_non_domain = session_manager._is_non_rubes_question(question)
                elif agent == 'axel':
                    is_non_domain = session_manager._is_non_axel_question(question)
                
                print(f"  Classification: {'Non-domain' if is_non_domain else 'Domain-specific'}")
                
                if is_non_domain:
                    print("  ✅ Correctly identified as non-domain question")
                    
                    # Test the response generation
                    if agent == 'larz':
                        response = await session_manager._generate_non_legal_response(question)
                    elif agent == 'rubes':
                        response = await session_manager._generate_non_rubes_response(question)
                    elif agent == 'axel':
                        response = await session_manager._generate_non_axel_response(question)
                    
                    print(f"  Response preview: {response[:100]}...")
                else:
                    print("  ❌ Incorrectly classified as domain-specific")
                    
            except Exception as e:
                print(f"  ❌ Error: {str(e)}")
    
    print("\n" + "=" * 60)
    print("🎯 Agent Intelligence Test Complete!")
    print("\nExpected behavior:")
    print("• All agents should correctly identify basic factual questions as non-domain")
    print("• Agents should provide helpful responses while acknowledging their primary expertise")
    print("• Responses should include online search capabilities for accurate answers")

if __name__ == "__main__":
    asyncio.run(test_agent_intelligence()) 