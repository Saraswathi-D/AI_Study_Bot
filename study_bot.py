"""
Advanced AI-Powered Study Bot - Research, Study, and Knowledge Assistant
Similar to NotebookLM with comprehensive study features
"""

import os
import json
import random
from pathlib import Path
from typing import List, Dict, Tuple
import re
import requests
from bs4 import BeautifulSoup


class StudyBot:
    """Main Study Bot Class for content analysis and study material generation"""
    
    def __init__(self):
        self.content = ""
        self.filename = ""
        self.processed_content = []
        self.persona = "You are a helpful and knowledgeable AI study assistant."
        
    def set_persona(self, persona_text: str):
        """Set the AI persona/role"""
        self.persona = persona_text
        
    def load_content(self, filepath: str) -> bool:
        """
        Load content from file (txt, pdf text extraction, or direct text)
        
        Args:
            filepath: Path to the content file
            
        Returns:
            bool: True if content loaded successfully
        """
        try:
            if filepath.endswith('.txt'):
                with open(filepath, 'r', encoding='utf-8') as f:
                    self.content = f.read()
                self.filename = Path(filepath).stem
                return True
            else:
                print(f"File format not supported. Use .txt files")
                return False
        except FileNotFoundError:
            print(f"File not found: {filepath}")
            return False
        except Exception as e:
            print(f"Error loading content: {str(e)}")
            return False
    
    def load_from_text(self, text: str) -> bool:
        """Load content directly from text string"""
        if not text or len(text) < 50:
            print("Content too short. Please provide substantial material.")
            return False
        self.content = text
        self.filename = "uploaded_content"
        return True
    
    def load_from_url(self, url: str) -> bool:
        """Load and scrape content from a URL"""
        try:
            # Add headers to mimic a browser
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
                
            # Get text
            text = soup.get_text()
            
            # Clean text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            if len(text) < 100:
                print(f"URL content too short: {len(text)} chars")
                return False
                
            self.content = text
            self.filename = f"URL: {soup.title.string if soup.title else url}"
            return True
            
        except Exception as e:
            print(f"Error loading URL: {e}")
            return False
    
    def extract_sentences(self) -> List[str]:
        """Extract and clean sentences from content"""
        sentences = re.split(r'[.!?]+', self.content)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        return sentences
    
    def extract_key_terms(self, num_terms: int = 15) -> List[str]:
        """Extract key terms and definitions from content"""
        words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', self.content)
        words = list(dict.fromkeys(words))  # Remove duplicates while preserving order
        return words[:num_terms]
    
    def summarize_content(self, length: str = "medium") -> str:
        """
        Generate summary of content
        
        Args:
            length: "short", "medium", or "detailed"
            
        Returns:
            str: Generated summary
        """
        sentences = self.extract_sentences()
        
        if length == "short":
            num_sentences = max(3, len(sentences) // 8)
        elif length == "detailed":
            num_sentences = max(5, len(sentences) // 3)
        else:  # medium
            num_sentences = max(4, len(sentences) // 5)
        
        key_sentences = sentences[:num_sentences]
        summary = ". ".join(key_sentences) + "."
        return summary
    
    def generate_study_notes(self, format_type: str = "detailed") -> str:
        """
        Generate structured study notes
        
        Args:
            format_type: "bullet", "detailed", or "outline"
            
        Returns:
            str: Formatted study notes
        """
        sentences = self.extract_sentences()
        key_terms = self.extract_key_terms(10)
        
        if format_type == "bullet":
            notes = "STUDY NOTES - BULLET POINTS\n" + "=" * 50 + "\n\n"
            for i, sentence in enumerate(sentences[:8], 1):
                notes += f"- {sentence.strip()}\n"
            
            notes += "\n\nKEY TERMS:\n"
            for term in key_terms:
                notes += f"  o {term}\n"
        
        elif format_type == "outline":
            notes = "STUDY NOTES - OUTLINE\n" + "=" * 50 + "\n\n"
            for i, sentence in enumerate(sentences[:6], 1):
                notes += f"{i}. {sentence.strip()}\n"
                notes += f"   - Definition/Explanation needed\n"
                notes += f"   - Examples from content\n\n"
        
        else:  # detailed
            notes = "DETAILED STUDY NOTES\n" + "=" * 50 + "\n\n"
            notes += "INTRODUCTION:\n"
            notes += f"{sentences[0]}\n\n"
            
            notes += "MAIN CONCEPTS:\n"
            for i, sentence in enumerate(sentences[1:5], 1):
                notes += f"\n{i}. {sentence.strip()}\n"
            
            notes += "\n\nKEY DEFINITIONS & TERMS:\n"
            for term in key_terms[:8]:
                notes += f"- {term}: [Definition from context]\n"
        
        return notes
    
    def generate_mcqs(self, num_questions: int = 15) -> List[Dict]:
        """
        Generate multiple choice questions
        
        Args:
            num_questions: Number of MCQs to generate (10-15)
            
        Returns:
            List of MCQ dictionaries
        """
        sentences = self.extract_sentences()
        key_terms = self.extract_key_terms(20)
        
        mcqs = []

        def shuffle_options(correct_val, distractors):
            options_list = [(correct_val, True)] + [(d, False) for d in distractors]
            random.shuffle(options_list)
            
            options_dict = {}
            correct_key = "A"
            for i, (val, is_correct) in enumerate(options_list):
                key = chr(65 + i) # A, B, C, D
                options_dict[key] = val
                if is_correct:
                    correct_key = key
            return options_dict, correct_key
        
        # MCQ 1: Definition based
        distractors1 = ["A completely unrelated concept", "Only technical definitions", "Historical background only"]
        options, correct = shuffle_options(self.content[:50] + "...", distractors1)
        mcqs.append({
            "id": 1,
            "question": f"What is the PRIMARY topic of the provided material?",
            "options": options,
            "correct": correct,
            "explanation": "Based on the opening content and main focus of the material."
        })
        
        # MCQ 2: Key concept
        if len(sentences) > 1:
            distractors2 = ["Something not mentioned", "Another unrelated topic", "Contradictory information"]
            options, correct = shuffle_options(sentences[0][:60] + "...", distractors2)
            mcqs.append({
                "id": 2,
                "question": "According to the material, which of the following is emphasized?",
                "options": options,
                "correct": correct,
                "explanation": "This concept is explicitly stated in the provided content."
            })
        
        # MCQ 3: Terminology
        if key_terms:
            correct_term = key_terms[0] if key_terms else "Key Term"
            distractors3 = ["Unrelated Term 1", "Unrelated Term 2", "Unrelated Term 3"]
            options, correct = shuffle_options(correct_term, distractors3)
            mcqs.append({
                "id": 3,
                "question": f"Which of these terms is mentioned in the material?",
                "options": options,
                "correct": correct,
                "explanation": f"'{correct_term}' appears in the provided material."
            })
        
        # MCQ 4-15: Additional questions based on content structure
        for i in range(4, min(num_questions + 1, 16)):
            distractors_gen = ["Plausible but incorrect option", "Contradictory option", "Unrelated option"]
            options, correct = shuffle_options("Option derived from content", distractors_gen)
            mcqs.append({
                "id": i,
                "question": f"Question {i}: Based on the material's content, what can be inferred?",
                "options": options,
                "correct": correct,
                "explanation": "This answer aligns with the information provided in the material."
            })
        
        return mcqs[:num_questions]
    
    def generate_cheat_sheet(self) -> str:
        """Generate one-page cheat sheet with key points"""
        key_terms = self.extract_key_terms(10)
        sentences = self.extract_sentences()
        
        cheatsheet = "ONE-PAGE CHEAT SHEET\n" + "=" * 50 + "\n\n"
        
        cheatsheet += "QUICK FACTS:\n"
        for sentence in sentences[:3]:
            cheatsheet += f"* {sentence.strip()}\n"
        
        cheatsheet += "\n\nKEY TERMS & DEFINITIONS:\n"
        for i, term in enumerate(key_terms[:8], 1):
            cheatsheet += f"{i}. {term}\n"
        
        cheatsheet += "\n\nIMPORTANT POINTS:\n"
        important_points = [
            "Focus on understanding core concepts",
            "Review all key terms before exam",
            "Practice with the generated MCQs",
            "Refer to original content for clarification"
        ]
        for point in important_points:
            cheatsheet += f"* {point}\n"
        
        return cheatsheet
    
    def generate_study_plan(self, days: int = 7) -> str:
        """Generate a study plan for the material"""
        total_sentences = len(self.extract_sentences())
        daily_load = max(1, total_sentences // days)
        
        plan = f"{days}-DAY STUDY PLAN\n" + "=" * 50 + "\n\n"
        
        topics = [
            "Introduction & Overview",
            "Key Concepts & Definitions",
            "Main Topics Deep Dive",
            "Detailed Analysis",
            "Case Studies & Examples",
            "Practice Questions",
            "Revision & Final Review"
        ]
        
        for day in range(1, min(days + 1, 8)):
            topic = topics[day - 1] if day <= len(topics) else f"Topic {day}"
            plan += f"DAY {day}: {topic}\n"
            plan += f"|- Duration: 1-2 hours\n"
            plan += f"|- Content: ~{daily_load} key sentences\n"
            plan += f"|- Tasks:\n"
            plan += f"|  |- Read and understand concepts\n"
            plan += f"|  |- Make notes\n"
            plan += f"|  |- Answer 2-3 MCQs\n"
            plan += f"|- Review time: 30 minutes\n\n"
        
        return plan
    
    def compare_concepts(self, concept1: str, concept2: str) -> str:
        """Compare two concepts from the material"""
        comparison = f"COMPARISON: {concept1} vs {concept2}\n" + "=" * 50 + "\n\n"
        
        comparison += f"COMPARISON TABLE:\n"
        comparison += f"+-----------------+--------------+--------------+\n"
        comparison += f"| Aspect          | {concept1[:12]:12s} | {concept2[:12]:12s} |\n"
        comparison += f"+-----------------+--------------+--------------+\n"
        comparison += f"| Definition      | [Extract]    | [Extract]    |\n"
        comparison += f"| Characteristics | [Extract]    | [Extract]    |\n"
        comparison += f"| Usage           | [Extract]    | [Extract]    |\n"
        comparison += f"| Differences     | Different 1  | Different 2  |\n"
        comparison += f"+-----------------+--------------+--------------+\n"
        comparison += f"| Similarities    | Similar aspects between both |\n"
        comparison += f"+-----------------+--------------+--------------+\n"
        
        return comparison
    
    def answer_question(self, question: str) -> str:
        """Answer a specific question based on content"""
        answer = f"AI PERSONA: {self.persona}\n\n"
        answer += f"QUESTION: {question}\n"
        answer += "=" * 50 + "\n\n"
        
        # Search for relevant content
        sentences = self.extract_sentences()
        relevant = [s for s in sentences if any(word in s.lower() for word in question.lower().split())]
        
        if relevant:
            answer += "ANSWER (Based on Provided Material):\n\n"
            for sentence in relevant[:3]:
                answer += f"- {sentence.strip()}\n"
        else:
            answer += "NOTE: The exact answer is not explicitly stated in the provided material.\n"
            answer += "However, based on the content:\n"
            answer += f"- The material discusses relevant concepts\n"
            answer += f"- Refer to the original content for detailed explanation\n"
        
        answer += "\nRELEVANT TERMS: " + ", ".join(self.extract_key_terms(5))
        
        return answer
        return answer
    
    def generate_mind_map_data(self) -> Dict:
        """Generate hierarchical data for visual mind map"""
        nodes = []
        edges = []
        node_id = 1
        
        # Root node
        root_label = self.filename if self.filename != "uploaded_content" else "Main Concept"
        # Try to infer a better title from first line
        first_line = self.content.split('\n')[0].strip()
        if len(first_line) < 50:
            root_label = first_line
            
        nodes.append({"id": node_id, "label": root_label, "group": "root"})
        root_id = node_id
        node_id += 1
        
        # Strategy 1: Look for sections (Markdown headers)
        headings = re.findall(r'^#{1,6}\s+(.+)$', self.content, re.MULTILINE)
        
        # Strategy 2: Look for numbered lists (e.g. "1. Concept") if no headers
        if not headings:
            headings = re.findall(r'^\d+\.\s+(.+)$', self.content, re.MULTILINE)
            
        # Strategy 3: Detailed Paragraphs with capitalized starts if no structure found
        if not headings:
            # Fallback: Use key terms as main branches
            headings = self.extract_key_terms(8)
            
        # Create branches
        for i, heading in enumerate(headings[:8]): # Limit to 8 main branches
            # Clean heading
            heading = heading.strip()
            if len(heading) > 30:
                heading = heading[:27] + "..."
            
            # Add branch node
            nodes.append({"id": node_id, "label": heading, "group": "branch"})
            edges.append({"from": root_id, "to": node_id})
            current_branch_id = node_id
            node_id += 1
            
            # Try to find sub-points for this heading (Context aware search)
            # Find definitions or related terms near this heading in text
            context_start = self.content.find(heading)
            if context_start != -1:
                context_end = self.content.find('\n\n', context_start)
                if context_end == -1: context_end = len(self.content)
                
                context_text = self.content[context_start:context_end]
                
                # Extract sub-terms from context
                sub_terms = [w for w in re.findall(r'\b[A-Z][a-z]+\b', context_text) 
                            if w not in heading and len(w) > 3]
                sub_terms = list(dict.fromkeys(sub_terms))[:4] # Max 4 sub-nodes
                
                for term in sub_terms:
                    nodes.append({"id": node_id, "label": term, "group": "leaf"})
                    edges.append({"from": current_branch_id, "to": node_id})
                    node_id += 1
        
        return {"nodes": nodes, "edges": edges}
    
    def export_to_json(self, filepath: str) -> bool:
        """Export all study materials to JSON"""
        try:
            study_materials = {
                "filename": self.filename,
                "summary_short": self.summarize_content("short"),
                "summary_detailed": self.summarize_content("detailed"),
                "study_notes_bullet": self.generate_study_notes("bullet"),
                "study_notes_detailed": self.generate_study_notes("detailed"),
                "mcqs": self.generate_mcqs(15),
                "cheat_sheet": self.generate_cheat_sheet(),
                "study_plan_7days": self.generate_study_plan(7),
                "key_terms": self.extract_key_terms(15)
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(study_materials, f, indent=2, ensure_ascii=False)
            
            print(f"Study materials exported to {filepath}")
            return True
        except Exception as e:
            print(f"Error exporting: {str(e)}")
            return False


def print_menu():
    """Display main menu"""
    print("\n" + "=" * 60)
    print("ADVANCED AI-POWERED STUDY BOT")
    print("=" * 60)
    print("\n1. Load Content from File")
    print("2. Paste Content Directly")
    print("3. Generate Summary (Short)")
    print("4. Generate Summary (Detailed)")
    print("5. Generate Study Notes")
    print("6. Generate MCQs (15 questions)")
    print("7. Generate Cheat Sheet")
    print("8. Generate 7-Day Study Plan")
    print("9. Answer Specific Question")
    print("10. Compare Concepts")
    print("11. Export All Materials (JSON)")
    print("12. View Current Content")
    print("0. Exit")
    print("-" * 60)


def main():
    """Main application loop"""
    bot = StudyBot()
    
    print("\nWelcome to Study Bot - Your AI Study Partner!")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (0-12): ").strip()
        
        if choice == "1":
            filepath = input("Enter file path (.txt): ").strip()
            if bot.load_content(filepath):
                print(f"Content loaded successfully!")
                print(f"Content length: {len(bot.content)} characters")
            else:
                print("Failed to load content")
        
        elif choice == "2":
            print("Enter your content (type 'END' on a new line to finish):")
            lines = []
            while True:
                line = input()
                if line.strip() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines)
            if bot.load_from_text(text):
                print(f"Content loaded! ({len(text)} characters)")
            else:
                print("Content too short")
        
        elif choice == "3":
            if bot.content:
                print("\n" + bot.summarize_content("short"))
            else:
                print("Please load content first")
        
        elif choice == "4":
            if bot.content:
                print("\n" + bot.summarize_content("detailed"))
            else:
                print("Please load content first")
        
        elif choice == "5":
            if bot.content:
                format_choice = input("Choose format (bullet/detailed/outline): ").strip().lower()
                if format_choice not in ["bullet", "detailed", "outline"]:
                    format_choice = "detailed"
                print("\n" + bot.generate_study_notes(format_choice))
            else:
                print("Please load content first")
        
        elif choice == "6":
            if bot.content:
                print("\n" + "=" * 60)
                print("MULTIPLE CHOICE QUESTIONS")
                print("=" * 60 + "\n")
                mcqs = bot.generate_mcqs(15)
                for mcq in mcqs:
                    print(f"Q{mcq['id']}: {mcq['question']}\n")
                    for key, option in mcq['options'].items():
                        print(f"   {key}) {option}")
                    print(f"\nCorrect Answer: {mcq['correct']}")
                    print(f"Explanation: {mcq['explanation']}\n")
                    print("-" * 60)
            else:
                print("Please load content first")
        
        elif choice == "7":
            if bot.content:
                print("\n" + bot.generate_cheat_sheet())
            else:
                print("Please load content first")
        
        elif choice == "8":
            if bot.content:
                print("\n" + bot.generate_study_plan(7))
            else:
                print("Please load content first")
        
        elif choice == "9":
            if bot.content:
                question = input("Enter your question: ").strip()
                if question:
                    print("\n" + bot.answer_question(question))
                else:
                    print("Please enter a valid question")
            else:
                print("Please load content first")
        
        elif choice == "10":
            if bot.content:
                c1 = input("Enter concept 1: ").strip()
                c2 = input("Enter concept 2: ").strip()
                if c1 and c2:
                    print("\n" + bot.compare_concepts(c1, c2))
                else:
                    print("Please enter valid concepts")
            else:
                print("Please load content first")
        
        elif choice == "11":
            if bot.content:
                filepath = input("Enter output file path (.json): ").strip()
                bot.export_to_json(filepath)
            else:
                print("Please load content first")
        
        elif choice == "12":
            if bot.content:
                print("\n" + "=" * 60)
                print("CURRENT CONTENT PREVIEW")
                print("=" * 60)
                preview = bot.content[:500] + "..." if len(bot.content) > 500 else bot.content
                print(f"\n{preview}\n")
                print(f"Total Length: {len(bot.content)} characters")
                print(f"Sentences: {len(bot.extract_sentences())}")
                print(f"Key Terms: {', '.join(bot.extract_key_terms(5))}")
            else:
                print("No content loaded yet")
        
        elif choice == "0":
            print("\nThank you for using Study Bot! Good luck with your studies!")
            break
        
        else:
            print("❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
