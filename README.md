# 📚 Study Bot - Advanced AI-Powered Study Assistant

A comprehensive, document-grounded study tool similar to NotebookLM that helps students understand, analyze, and master academic content.

## 🎯 Features

### Core Functionality
- ✅ **Content Upload & Processing** - Support for text and file-based content
- ✅ **Smart Summarization** - Short, medium, and detailed summaries
- ✅ **Study Notes Generation** - Bullet points, detailed, and outline formats
- ✅ **MCQ Generation** - 10-15 exam-ready multiple-choice questions
- ✅ **Cheat Sheet Creator** - One-page quick reference guide
- ✅ **Study Planning** - Customizable revision schedules
- ✅ **Q&A System** - Answer specific questions from content
- ✅ **Text Analysis** - Statistics, key terms, and insights
- ✅ **Concept Comparison** - Compare related concepts side-by-side

### Advanced Features
- 📊 Performance Analytics
- 📅 Revision Schedules
- 🎯 Weak Area Identification
- 📋 Report Generation
- 💾 JSON/Text Export
- 🌐 Web API Interface
- 📱 REST API Endpoints

## 📦 Installation

### Requirements
- Python 3.8+
- pip (Python package manager)

### Setup

```bash
# Navigate to the project directory
cd d:\4 sem\study_bot

# Install dependencies
pip install -r requirements.txt
```

## 🚀 Usage

### 1. Command-Line Interface (CLI)

```bash
python study_bot.py
```

**Menu Options:**
1. Load Content from File
2. Paste Content Directly
3. Generate Summary (Short)
4. Generate Summary (Detailed)
5. Generate Study Notes
6. Generate MCQs (15 questions)
7. Generate Cheat Sheet
8. Generate 7-Day Study Plan
9. Answer Specific Question
10. Compare Concepts
11. Export All Materials (JSON)
12. View Current Content

**Example Usage:**
```
1. Choose option 2 to paste content
2. Copy and paste your study material
3. Type 'END' to finish
4. Select option 6 to generate MCQs
5. View the questions with answers and explanations
```

### 2. Web API Interface

Start the Flask web server:

```bash
python web_app.py
```

Access at `http://localhost:5000`

#### API Endpoints

**POST /upload**
```bash
curl -X POST http://localhost:5000/upload \
  -H "Content-Type: application/json" \
  -d '{"content": "Your study material here..."}'
```

**POST /summarize**
```bash
curl -X POST http://localhost:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{"length": "medium"}'
```

**POST /generate-mcqs**
```bash
curl -X POST http://localhost:5000/generate-mcqs \
  -H "Content-Type: application/json" \
  -d '{"num_questions": 15}'
```

**POST /generate-notes**
```bash
curl -X POST http://localhost:5000/generate-notes \
  -H "Content-Type: application/json" \
  -d '{"format": "detailed"}'
```

**POST /cheat-sheet**
```bash
curl -X POST http://localhost:5000/cheat-sheet \
  -H "Content-Type: application/json"
```

**POST /study-plan**
```bash
curl -X POST http://localhost:5000/study-plan \
  -H "Content-Type: application/json" \
  -d '{"days": 7}'
```

**POST /answer-question**
```bash
curl -X POST http://localhost:5000/answer-question \
  -H "Content-Type: application/json" \
  -d '{"question": "What is machine learning?"}'
```

**GET /statistics**
```bash
curl http://localhost:5000/statistics
```

**POST /export**
```bash
curl -X POST http://localhost:5000/export \
  -H "Content-Type: application/json"
```

## 📁 Project Structure

```
study_bot/
├── study_bot.py          # Main Study Bot application
├── utilities.py          # Advanced utilities and tools
├── web_app.py            # Flask web interface
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## 🔧 Modules & Classes

### StudyBot (study_bot.py)
**Main class for content processing**

Methods:
- `load_content(filepath)` - Load from file
- `load_from_text(text)` - Load from text string
- `summarize_content(length)` - Generate summary
- `generate_study_notes(format_type)` - Create study notes
- `generate_mcqs(num_questions)` - Generate MCQs
- `generate_cheat_sheet()` - Create cheat sheet
- `generate_study_plan(days)` - Create study schedule
- `answer_question(question)` - Answer specific questions
- `export_to_json(filepath)` - Export all materials

### TextProcessor (utilities.py)
**Advanced text analysis**

Methods:
- `extract_paragraphs(text)` - Extract paragraphs
- `extract_headings(text)` - Extract headings
- `extract_lists(text)` - Extract bullet points
- `calculate_reading_time(text)` - Estimate reading time
- `get_text_statistics(text)` - Get comprehensive statistics

### MCQGenerator (utilities.py)
**Advanced MCQ generation**

Methods:
- `generate_definition_mcq()` - Definition-based MCQs
- `generate_comprehension_mcq()` - Comprehension questions
- `generate_analysis_mcq()` - Analysis questions

### ExamPrep (utilities.py)
**Exam preparation tools**

Methods:
- `create_mock_test()` - Create mock tests
- `generate_weak_area_analysis()` - Analyze performance
- `create_revision_schedule()` - Create schedules

### ReportGenerator (utilities.py)
**Professional report generation**

Methods:
- `generate_full_report()` - Generate comprehensive report
- `export_report_to_file()` - Export to file

## 📊 Supported Content Types

- ✅ Plain text files (.txt)
- ✅ Direct text input
- ✅ Lecture notes
- ✅ Research papers
- ✅ Study materials
- ✅ Book chapters
- ✅ Online content (when pasted)

## 🎓 Use Cases

### For Students
- Quickly summarize dense study materials
- Generate practice MCQs for exams
- Create revision notes and cheat sheets
- Understand complex concepts
- Plan efficient study schedules

### For Teachers
- Generate exam questions from textbooks
- Create study guides for students
- Analyze document content
- Generate multiple study formats

### For Researchers
- Analyze and summarize papers
- Extract key information
- Generate concept comparisons
- Create professional reports

## 📝 Example Output

### Summary Output
```
📊 CONTENT SUMMARY
==================================================

Machine Learning is a subset of Artificial Intelligence 
that enables systems to learn and improve from experience. 
Key types include supervised, unsupervised, and 
reinforcement learning...
```

### MCQ Output
```
Q1: What is the PRIMARY topic of the provided material?
   A) Machine Learning Fundamentals
   B) A completely unrelated concept
   C) Only technical definitions
   D) Historical background only

✅ Correct Answer: A
📝 Explanation: Based on the opening content and main focus.
```

### Study Notes Output
```
📚 DETAILED STUDY NOTES
==================================================

INTRODUCTION:
Machine Learning is a subset of Artificial Intelligence...

MAIN CONCEPTS:
1. Supervised Learning: Learning from labeled data...
2. Unsupervised Learning: Learning from unlabeled data...

KEY DEFINITIONS & TERMS:
• Machine Learning: AI subset enabling system learning
• Feature: Individual measurable property
• Model: Mathematical representation
```

## ⚙️ Configuration

### Text Processing Parameters
- Minimum content length: 50 characters
- Maximum questions per generation: 50
- Default question count: 15
- Reading speed: 200 words/minute (default)

### API Configuration
- Default port: 5000
- Debug mode: Enabled (can be disabled)
- CORS: Enabled for cross-origin requests

## 🔐 Data Privacy

✅ **Document-Grounded Only**: All answers come from your uploaded content
✅ **No External Knowledge**: Won't use internet or training data
✅ **Local Processing**: Can run completely offline
✅ **No Data Retention**: Content processed in-session only

## 🐛 Troubleshooting

### Problem: "Content too short"
**Solution**: Provide at least 50 characters of content

### Problem: "Please load content first"
**Solution**: Use option 1 or 2 to upload content before generating materials

### Problem: Import errors
**Solution**: Run `pip install -r requirements.txt`

### Problem: Port 5000 already in use
**Solution**: Change port in web_app.py: `app.run(port=5001)`

## 📈 Performance Tips

1. **For large documents**: Split into sections and process separately
2. **For better MCQs**: Provide well-structured content
3. **For detailed notes**: Use "detailed" format for comprehensive output
4. **For accuracy**: Review generated content against original material

## 🚀 Future Enhancements

- [ ] PDF file support
- [ ] Image/OCR support
- [ ] Multi-language support
- [ ] Database storage
- [ ] User authentication
- [ ] Collaborative features
- [ ] Advanced NLP models
- [ ] Audio transcription support

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the example outputs
3. Verify content format and length
4. Check Python version (3.8+)

## 📚 Learning Resources

- Python Documentation: https://docs.python.org/3/
- Flask Documentation: https://flask.palletsprojects.com/
- JSON Guide: https://www.json.org/

---

**Version**: 1.0.0  
**Last Updated**: January 2026  
**Status**: Active Development

Happy Learning! 🎓📚
