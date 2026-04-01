"""
Test Script for Study Bot
Comprehensive testing of all features
"""

import sys
from study_bot import StudyBot
from utilities import TextProcessor, MCQGenerator, ExamPrep, ReportGenerator

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"🧪 {title}")
    print("=" * 70 + "\n")

def test_basic_loading():
    """Test basic content loading"""
    print_header("TEST 1: Basic Content Loading")
    
    bot = StudyBot()
    sample_text = """
    Artificial Intelligence is transforming the world. Machine Learning,
    Deep Learning, and Neural Networks are key technologies driving this
    transformation across industries.
    """
    
    if bot.load_from_text(sample_text):
        print(f"✅ Content loaded successfully")
        print(f"   Content length: {len(bot.content)} characters")
        print(f"   Sentences detected: {len(bot.extract_sentences())}")
        print(f"   Key terms extracted: {', '.join(bot.extract_key_terms(3))}")
        return True
    else:
        print("❌ Failed to load content")
        return False

def test_summarization():
    """Test summarization feature"""
    print_header("TEST 2: Summarization")
    
    bot = StudyBot()
    sample_text = """
    Python is a high-level programming language known for its simplicity and readability.
    It's widely used in web development, data science, artificial intelligence, and 
    scientific computing. Python's extensive library ecosystem and active community 
    make it an excellent choice for beginners and experienced developers alike.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        short_summary = bot.summarize_content("short")
        medium_summary = bot.summarize_content("medium")
        detailed_summary = bot.summarize_content("detailed")
        
        print("✅ Summarization working")
        print(f"\n📝 Short Summary ({len(short_summary)} chars):")
        print(f"   {short_summary[:100]}...")
        print(f"\n📝 Medium Summary ({len(medium_summary)} chars):")
        print(f"   {medium_summary[:100]}...")
        print(f"\n📝 Detailed Summary ({len(detailed_summary)} chars):")
        print(f"   {detailed_summary[:100]}...")
        return True
    except Exception as e:
        print(f"❌ Summarization failed: {e}")
        return False

def test_mcq_generation():
    """Test MCQ generation"""
    print_header("TEST 3: MCQ Generation")
    
    bot = StudyBot()
    sample_text = """
    Photosynthesis is a biological process where plants convert light energy into 
    chemical energy. It occurs in two main stages: the light-dependent reactions 
    and the light-independent reactions (Calvin cycle). The process produces glucose 
    and oxygen as essential products for life on Earth.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        mcqs = bot.generate_mcqs(5)
        
        print(f"✅ Generated {len(mcqs)} MCQs")
        
        for i, mcq in enumerate(mcqs[:2], 1):
            print(f"\nQuestion {i}:")
            print(f"   Q: {mcq['question'][:60]}...")
            print(f"   Correct: {mcq['correct']}")
            print(f"   Explanation: {mcq['explanation'][:60]}...")
        
        return True
    except Exception as e:
        print(f"❌ MCQ generation failed: {e}")
        return False

def test_study_notes():
    """Test study notes generation"""
    print_header("TEST 4: Study Notes Generation")
    
    bot = StudyBot()
    sample_text = """
    The Solar System consists of the Sun, eight planets, their moons, and other
    celestial bodies. The planets in order from the Sun are Mercury, Venus, Earth,
    Mars, Jupiter, Saturn, Uranus, and Neptune. Each planet has unique characteristics
    and plays an important role in maintaining the balance of our solar system.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        bullet_notes = bot.generate_study_notes("bullet")
        detailed_notes = bot.generate_study_notes("detailed")
        
        print("✅ Study notes generated")
        print(f"\n📌 Bullet Points ({len(bullet_notes)} chars):")
        print(f"   {bullet_notes[:150]}...")
        print(f"\n📝 Detailed Notes ({len(detailed_notes)} chars):")
        print(f"   {detailed_notes[:150]}...")
        
        return True
    except Exception as e:
        print(f"❌ Study notes failed: {e}")
        return False

def test_cheat_sheet():
    """Test cheat sheet generation"""
    print_header("TEST 5: Cheat Sheet Generation")
    
    bot = StudyBot()
    sample_text = """
    Quantum Computing uses quantum bits (qubits) instead of classical bits.
    Qubits can exist in superposition, allowing quantum computers to process
    information exponentially faster than classical computers for certain tasks.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        cheatsheet = bot.generate_cheat_sheet()
        
        print("✅ Cheat sheet generated")
        print(f"\n📄 Cheat Sheet Preview ({len(cheatsheet)} chars):")
        print(f"   {cheatsheet[:200]}...")
        
        return True
    except Exception as e:
        print(f"❌ Cheat sheet failed: {e}")
        return False

def test_study_plan():
    """Test study plan generation"""
    print_header("TEST 6: Study Plan Generation")
    
    bot = StudyBot()
    sample_text = """
    Biology is the study of living organisms. It includes anatomy, physiology,
    genetics, ecology, and evolution. Understanding biology is crucial for
    medicine, agriculture, and environmental conservation.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        plan = bot.generate_study_plan(3)
        
        print("✅ Study plan generated")
        print(f"\n📅 Study Plan Preview ({len(plan)} chars):")
        print(f"   {plan[:200]}...")
        
        return True
    except Exception as e:
        print(f"❌ Study plan failed: {e}")
        return False

def test_question_answering():
    """Test question answering"""
    print_header("TEST 7: Question Answering")
    
    bot = StudyBot()
    sample_text = """
    Chemistry studies matter and its properties. The periodic table organizes
    elements by atomic number and chemical properties. Atoms bond together to
    form molecules, which make up all the matter we can see and touch.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        answer = bot.answer_question("What is the periodic table?")
        
        print("✅ Question answering working")
        print(f"\n❓ Question: What is the periodic table?")
        print(f"\n📝 Answer Preview ({len(answer)} chars):")
        print(f"   {answer[:200]}...")
        
        return True
    except Exception as e:
        print(f"❌ Question answering failed: {e}")
        return False

def test_text_processor():
    """Test text processing utilities"""
    print_header("TEST 8: Text Processing Utilities")
    
    sample_text = """
    Natural Language Processing enables computers to understand human language.
    It involves tokenization, parsing, and semantic analysis.
    """
    
    try:
        stats = TextProcessor.get_text_statistics(sample_text)
        
        print("✅ Text processing working")
        print(f"\n📊 Text Statistics:")
        print(f"   Characters: {stats['total_characters']}")
        print(f"   Words: {stats['total_words']}")
        print(f"   Sentences: {stats['total_sentences']}")
        print(f"   Reading time: {stats['reading_time_minutes']} minute(s)")
        
        return True
    except Exception as e:
        print(f"❌ Text processing failed: {e}")
        return False

def test_export():
    """Test export functionality"""
    print_header("TEST 9: Export Functionality")
    
    bot = StudyBot()
    sample_text = """
    Data Science combines statistics, programming, and domain knowledge.
    It's used to extract insights from data and support decision-making.
    """
    
    bot.load_from_text(sample_text)
    
    try:
        filepath = "test_export.json"
        if bot.export_to_json(filepath):
            print("✅ Export successful")
            print(f"   File: {filepath}")
            print(f"   Check the file for exported materials")
            return True
        else:
            print("❌ Export failed")
            return False
    except Exception as e:
        print(f"❌ Export failed: {e}")
        return False

def test_edge_cases():
    """Test edge cases and error handling"""
    print_header("TEST 10: Edge Cases & Error Handling")
    
    bot = StudyBot()
    tests_passed = 0
    tests_total = 0
    
    # Test: Too short content
    tests_total += 1
    if not bot.load_from_text("short"):
        print("✅ Correctly rejected too-short content")
        tests_passed += 1
    
    # Test: Empty content
    tests_total += 1
    if not bot.load_from_text(""):
        print("✅ Correctly rejected empty content")
        tests_passed += 1
    
    # Test: Valid content
    tests_total += 1
    if bot.load_from_text("This is a test with sufficient length content"):
        print("✅ Correctly accepted valid content")
        tests_passed += 1
    
    # Test: Very large number of MCQs
    tests_total += 1
    mcqs = bot.generate_mcqs(100)
    if len(mcqs) <= 50:  # Should be capped at 50
        print(f"✅ MCQ count correctly limited to {len(mcqs)}")
        tests_passed += 1
    
    print(f"\n   Passed: {tests_passed}/{tests_total} edge case tests")
    return tests_passed == tests_total

def run_all_tests():
    """Run all tests"""
    print("\n")
    print("█" * 70)
    print("█ 🧪 STUDY BOT - COMPREHENSIVE TEST SUITE")
    print("█" * 70)
    
    tests = [
        ("Basic Loading", test_basic_loading),
        ("Summarization", test_summarization),
        ("MCQ Generation", test_mcq_generation),
        ("Study Notes", test_study_notes),
        ("Cheat Sheet", test_cheat_sheet),
        ("Study Plan", test_study_plan),
        ("Question Answering", test_question_answering),
        ("Text Processing", test_text_processor),
        ("Export", test_export),
        ("Edge Cases", test_edge_cases),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")
            results.append((test_name, False))
    
    # Print summary
    print("\n")
    print("=" * 70)
    print("📊 TEST SUMMARY")
    print("=" * 70 + "\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\n{'─' * 70}")
    print(f"Total: {passed}/{total} tests passed")
    percentage = (passed / total * 100) if total > 0 else 0
    print(f"Success Rate: {percentage:.1f}%")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Study Bot is ready to use!")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the output above.")
        return 1

if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
