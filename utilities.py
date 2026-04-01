"""
Utility module for Study Bot - Advanced features
Handles PDF processing, text analysis, and report generation
"""

import re
from datetime import datetime
from typing import List, Dict, Tuple
from fpdf import FPDF
from docx import Document
from docx.shared import Pt, Inches


class TextProcessor:
    """Advanced text processing utilities"""
    
    @staticmethod
    def extract_paragraphs(text: str) -> List[str]:
        """Extract paragraphs from text"""
        paragraphs = re.split(r'\n\n+', text)
        return [p.strip() for p in paragraphs if len(p.strip()) > 20]
    
    @staticmethod
    def extract_headings(text: str) -> List[str]:
        """Extract headings and titles"""
        headings = re.findall(r'^#{1,6}\s+(.+)$', text, re.MULTILINE)
        return headings
    
    @staticmethod
    def extract_lists(text: str) -> List[str]:
        """Extract bullet points and numbered lists"""
        items = re.findall(r'[-•*]\s+(.+)$|^\d+\.\s+(.+)$', text, re.MULTILINE)
        return [item[0] or item[1] for item in items]
    
    @staticmethod
    def calculate_reading_time(text: str, wpm: int = 200) -> int:
        """Calculate estimated reading time in minutes"""
        words = len(text.split())
        return max(1, words // wpm)
    
    @staticmethod
    def get_text_statistics(text: str) -> Dict:
        """Get comprehensive text statistics"""
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        
        return {
            "total_characters": len(text),
            "total_words": len(words),
            "total_sentences": len([s for s in sentences if s.strip()]),
            "average_word_length": sum(len(w) for w in words) / len(words) if words else 0,
            "reading_time_minutes": TextProcessor.calculate_reading_time(text),
            "unique_words": len(set(w.lower() for w in words))
        }


class MCQGenerator:
    """Advanced MCQ generation with multiple question types"""
    
    @staticmethod
    def generate_definition_mcq(term: str, definition: str) -> Dict:
        """Generate definition-based MCQ"""
        return {
            "type": "Definition",
            "question": f"What is the definition of '{term}'?",
            "correct_option": definition,
            "distractors": [
                "A related but different concept",
                "An antonym or opposite concept",
                "An unrelated concept"
            ]
        }
    
    @staticmethod
    def generate_comprehension_mcq(passage: str, answer_span: str) -> Dict:
        """Generate comprehension-based MCQ"""
        return {
            "type": "Comprehension",
            "passage": passage,
            "question": f"Based on the passage, what is the main idea?",
            "correct_option": answer_span,
            "distractors": [
                "A minor detail from the passage",
                "An inference not supported by text",
                "Information contradicting the passage"
            ]
        }
    
    @staticmethod
    def generate_analysis_mcq(concept: str) -> Dict:
        """Generate analysis and application MCQ"""
        return {
            "type": "Analysis",
            "question": f"Which of the following best analyzes {concept}?",
            "correct_option": "The comprehensive and detailed analysis",
            "distractors": [
                "Incomplete analysis",
                "Incorrect interpretation",
                "Out-of-context application"
            ]
        }


class NotesGenerator:
    """Generate various types of study notes"""
    
    @staticmethod
    def generate_mind_map(main_topic: str, subtopics: List[str]) -> str:
        """Generate text-based mind map"""
        mindmap = f"\n🧠 MIND MAP: {main_topic}\n"
        mindmap += "=" * 50 + "\n\n"
        mindmap += f"           ┌─────────────────┐\n"
        mindmap += f"           │  {main_topic:15s} │\n"
        mindmap += f"           └─────────────────┘\n"
        mindmap += f"                   |\n"
        
        for i, subtopic in enumerate(subtopics[:5]):
            if i == 0:
                mindmap += f"      ┌────┼────┐\n"
            mindmap += f"      │              │\n"
            mindmap += f"  ┌───┴───┐     ┌───┴───┐\n"
            mindmap += f"  │{subtopic:7s}│     │       │\n"
        
        return mindmap
    
    @staticmethod
    def generate_flash_cards(terms_definitions: Dict[str, str]) -> str:
        """Generate flashcard-style notes"""
        cards = "📇 FLASHCARDS\n" + "=" * 50 + "\n\n"
        
        for i, (term, definition) in enumerate(terms_definitions.items(), 1):
            cards += f"Card {i}:\n"
            cards += f"┌─────────────────────────────────┐\n"
            cards += f"│ FRONT: {term:20s}     │\n"
            cards += f"├─────────────────────────────────┤\n"
            cards += f"│ BACK:  {definition:20s}    │\n"
            cards += f"└─────────────────────────────────┘\n\n"
        
        return cards
    
    @staticmethod
    def generate_timeline(events: List[Tuple[str, str]]) -> str:
        """Generate timeline of events/concepts"""
        timeline = "📅 TIMELINE\n" + "=" * 50 + "\n\n"
        
        for i, (period, event) in enumerate(events):
            timeline += f"{'|' if i > 0 else ' '}\n"
            timeline += f"├─ {period}\n"
            timeline += f"|  └─ {event}\n"
        
        return timeline


class ExamPrep:
    """Exam preparation tools"""
    
    @staticmethod
    def create_mock_test(questions: List[Dict], time_limit: int = 60) -> Dict:
        """Create a mock test with scoring"""
        return {
            "test_name": f"Mock Test - {datetime.now().strftime('%Y-%m-%d')}",
            "total_questions": len(questions),
            "time_limit_minutes": time_limit,
            "questions": questions,
            "instructions": [
                "Read each question carefully",
                "Select the most appropriate answer",
                "Do not leave questions unanswered if possible",
                "Manage your time effectively"
            ]
        }
    
    @staticmethod
    def generate_weak_area_analysis(score: int, total: int, topics: Dict[str, int]) -> str:
        """Analyze weak areas from test performance"""
        percentage = (score / total) * 100
        
        analysis = f"\n📊 PERFORMANCE ANALYSIS\n" + "=" * 50 + "\n\n"
        analysis += f"Score: {score}/{total} ({percentage:.1f}%)\n\n"
        analysis += f"Performance Level: "
        
        if percentage >= 80:
            analysis += "Excellent! 🌟\n"
        elif percentage >= 60:
            analysis += "Good! 👍\n"
        elif percentage >= 40:
            analysis += "Needs Improvement 📚\n"
        else:
            analysis += "Requires Focus 🎯\n"
        
        analysis += f"\nWeak Areas (Need Revision):\n"
        for topic, incorrect in topics.items():
            if incorrect > 0:
                analysis += f"• {topic}: {incorrect} incorrect\n"
        
        return analysis
    
    @staticmethod
    def create_revision_schedule(total_topics: int, days_available: int) -> str:
        """Generate revision schedule"""
        schedule = f"📅 {days_available}-DAY REVISION SCHEDULE\n" + "=" * 50 + "\n\n"
        
        topics_per_day = max(1, total_topics // days_available)
        
        for day in range(1, days_available + 1):
            schedule += f"Day {day}:\n"
            schedule += f"├─ Morning (2 hours): Review {topics_per_day} topics\n"
            schedule += f"├─ Afternoon (1.5 hours): Practice MCQs\n"
            schedule += f"├─ Evening (1 hour): Revision & clarification\n"
            schedule += f"└─ Night: Quick review before sleep\n\n"
        
        return schedule


class ReportGenerator:
    """Generate professional study reports"""
    
    @staticmethod
    def generate_full_report(content: str, summary: str, mcqs: List[Dict], 
                            notes: str, study_plan: str) -> str:
        """Generate comprehensive study report"""
        report = "=" * 70 + "\n"
        report += "📋 COMPREHENSIVE STUDY REPORT\n"
        report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        report += "=" * 70 + "\n\n"
        
        report += "📄 TABLE OF CONTENTS\n"
        report += "1. Executive Summary\n"
        report += "2. Content Analysis\n"
        report += "3. Study Notes\n"
        report += "4. Practice Questions\n"
        report += "5. Study Schedule\n"
        report += "6. Key Terms & Definitions\n\n"
        
        report += "-" * 70 + "\n"
        report += "1. EXECUTIVE SUMMARY\n"
        report += "-" * 70 + "\n"
        report += summary + "\n\n"
        
        report += "-" * 70 + "\n"
        report += "2. STUDY NOTES\n"
        report += "-" * 70 + "\n"
        report += notes + "\n\n"
        
        report += "-" * 70 + "\n"
        report += f"3. PRACTICE QUESTIONS ({len(mcqs)} MCQs)\n"
        report += "-" * 70 + "\n"
        for mcq in mcqs[:5]:  # Show first 5
            report += f"Q: {mcq.get('question', 'Question')}\n"
        report += f"... and {len(mcqs)-5} more questions\n\n"
        
        report += "-" * 70 + "\n"
        report += "4. STUDY SCHEDULE\n"
        report += "-" * 70 + "\n"
        report += study_plan + "\n\n"
        
        report += "=" * 70 + "\n"
        report += "END OF REPORT\n"
        report += "=" * 70 + "\n"
        
        return report
    
    @staticmethod
    def export_report_to_file(report: str, filename: str) -> bool:
        """Export report to text file"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(report)
            return True
        except Exception as e:
            print(f"Error exporting report: {e}")
            return False

    @staticmethod
    def export_report_to_pdf(content: str, summary: str, mcqs: List[Dict], 
                           notes: str, study_plan: str, filename: str) -> bool:
        """Export report to PDF file"""
        try:
            class PDF(FPDF):
                def header(self):
                    self.set_font('Arial', 'B', 15)
                    self.cell(0, 10, 'Study Bot Report', 0, 1, 'C')
                    self.ln(10)
                
                def footer(self):
                    self.set_y(-15)
                    self.set_font('Arial', 'I', 8)
                    self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

            pdf = PDF()
            pdf.add_page()
            
            # Title Area
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt=f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=1, align="C")
            pdf.ln(10)

            def add_section(title, body):
                pdf.set_font("Arial", 'B', 14)
                pdf.cell(0, 10, title, 0, 1, 'L')
                pdf.ln(5)
                pdf.set_font("Arial", size=11)
                # Handle unicode issues
                safe_body = body.encode('latin-1', 'replace').decode('latin-1')
                pdf.multi_cell(0, 8, safe_body)
                pdf.ln(10)

            # 1. Executive Summary
            add_section("1. EXECUTIVE SUMMARY", summary)
            
            # 2. Study Notes
            add_section("2. STUDY NOTES", notes)
            
            # 3. Practice Questions
            mcq_text = ""
            for i, mcq in enumerate(mcqs, 1):
                mcq_text += f"Q{i}: {mcq.get('question', 'Question')}\n"
                options = mcq.get('options', {})
                if isinstance(options, dict):
                    for key, val in options.items():
                        mcq_text += f"   {key}) {val}\n"
                
                mcq_text += f"   Correct Answer: {mcq.get('correct', 'N/A')}\n"
                mcq_text += f"   Explanation: {mcq.get('explanation', '')}\n"
                mcq_text += f"\n"
            add_section(f"3. PRACTICE QUESTIONS ({len(mcqs)} MCQs)", mcq_text)
            
            # 4. Study Schedule
            add_section("4. STUDY SCHEDULE", study_plan)
            
            pdf.output(filename)
            return True
        except Exception as e:
            print(f"Error exporting PDF report: {e}")
            return False

    @staticmethod
    def export_report_to_docx(content: str, summary: str, mcqs: List[Dict], 
                             notes: str, study_plan: str, filename: str) -> bool:
        """Export report to DOCX file"""
        try:
            doc = Document()
            doc.add_heading('Study Bot Report', 0)
            
            doc.add_paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # 1. Executive Summary
            doc.add_heading('1. EXECUTIVE SUMMARY', level=1)
            doc.add_paragraph(summary)
            
            # 2. Study Notes
            doc.add_heading('2. STUDY NOTES', level=1)
            doc.add_paragraph(notes)
            
            # 3. Practice Questions
            doc.add_heading(f'3. PRACTICE QUESTIONS ({len(mcqs)} MCQs)', level=1)
            for i, mcq in enumerate(mcqs, 1):
                p = doc.add_paragraph(style='List Number')
                p.add_run(f"Q: {mcq.get('question', 'Question')}").bold = True
                
                options = mcq.get('options', {})
                if isinstance(options, dict):
                    for key, val in options.items():
                        doc.add_paragraph(f"{key}) {val}", style='List Bullet')
                
                ans_p = doc.add_paragraph()
                ans_p.add_run(f"Correct Answer: {mcq.get('correct', 'N/A')}").italic = True
                doc.add_paragraph(f"Explanation: {mcq.get('explanation', '')}")
                doc.add_paragraph() # Spacer
            
            # 4. Study Schedule
            doc.add_heading('4. STUDY SCHEDULE', level=1)
            doc.add_paragraph(study_plan)
            
            doc.save(filename)
            return True
        except Exception as e:
            print(f"Error exporting Word report: {e}")
            return False


# Example utility functions
def create_sample_content() -> str:
    """Create sample content for testing"""
    return """
    Machine Learning Fundamentals
    
    Machine Learning is a subset of Artificial Intelligence that enables systems to learn 
    and improve from experience without being explicitly programmed. It focuses on developing 
    algorithms that can access data and use it to learn for themselves.
    
    Key Concepts:
    
    1. Supervised Learning: A learning paradigm where the algorithm learns from labeled data. 
    The algorithm tries to learn the mapping function from input to output.
    
    2. Unsupervised Learning: The algorithm learns patterns from unlabeled data. It discovers 
    hidden structures or patterns in the data without predefined output labels.
    
    3. Reinforcement Learning: An algorithm learns by interacting with an environment and 
    receiving rewards or penalties for its actions.
    
    Important Terms:
    
    - Feature: An individual measurable property or characteristic of data
    - Model: A mathematical representation of a real-world process
    - Training: The process of feeding data to an algorithm to learn patterns
    - Prediction: The output generated by a trained model for new inputs
    """

if __name__ == "__main__":
    # Test utilities
    content = create_sample_content()
    stats = TextProcessor.get_text_statistics(content)
    print("Text Statistics:", stats)
