# 🚀 Quick Start Guide - Study Bot

## 5-Minute Setup

### Step 1: Install Python (if not already installed)
- Download from https://www.python.org/downloads/
- Ensure Python 3.8 or higher is installed

### Step 2: Navigate to Project Directory
```bash
cd d:\4 sem\study_bot
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Study Bot
```bash
python study_bot.py
```

## 🎯 Quick Start Workflow

### For First-Time Users

1. **Launch the application**
   ```bash
   python study_bot.py
   ```

2. **Upload your content**
   - Choose option 2: "Paste Content Directly"
   - Copy-paste your study material
   - Type 'END' on a new line when done

3. **Generate what you need**
   - Option 3-4: Quick summary
   - Option 6: Practice MCQs
   - Option 7: Cheat sheet
   - Option 5: Detailed notes

4. **Export your materials** (Optional)
   - Option 11: Save everything as JSON

### Most Common Tasks

#### Generate MCQs in 30 seconds
```
1. Paste content (option 2)
2. Generate MCQs (option 6)
3. View 15 questions with answers
```

#### Create Study Notes
```
1. Paste content (option 2)
2. Generate Study Notes (option 5)
3. Choose format (bullet/detailed)
```

#### Make a Cheat Sheet
```
1. Paste content (option 2)
2. Generate Cheat Sheet (option 7)
3. Print or save
```

## 🌐 Web Interface Quick Start

### Start Web Server
```bash
python web_app.py
```

### Access the API
- Open browser: `http://localhost:5000`
- See all available endpoints

### Example: Upload Content & Get MCQs

```bash
# Step 1: Upload content
curl -X POST http://localhost:5000/upload \
  -H "Content-Type: application/json" \
  -d '{"content": "Machine Learning is a subset of AI..."}'

# Step 2: Generate MCQs
curl -X POST http://localhost:5000/generate-mcqs \
  -H "Content-Type: application/json" \
  -d '{"num_questions": 15}'
```

## 📝 Example Content

### Sample 1: Science Topic
```
Photosynthesis is the process by which green plants and some bacteria use 
sunlight to produce organic matter from carbon dioxide and water. It's a 
crucial process for life on Earth, producing the oxygen we breathe...
```

### Sample 2: History Topic
```
The French Revolution occurred from 1789 to 1799. It fundamentally changed 
European society and political systems. Key events include the storming of 
the Bastille, Declaration of the Rights of Man, and the Reign of Terror...
```

### Sample 3: Mathematics Topic
```
Calculus is a branch of mathematics that studies continuous change. 
It's divided into two main parts: differential calculus (studying rates 
of change) and integral calculus (studying accumulation of quantities)...
```

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Requirements.txt installed
- [ ] study_bot.py runs without errors
- [ ] Content uploads successfully
- [ ] MCQs generate in under 5 seconds
- [ ] All output formats readable

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError" | Run: `pip install -r requirements.txt` |
| Content too short | Provide at least 50 characters |
| Nothing happens | Press Enter after pasting content + END |
| Web server won't start | Port 5000 busy? Try port 5001 |

## 📚 File Structure After Setup

```
study_bot/
├── study_bot.py (Main CLI application)
├── utilities.py (Helper functions)
├── web_app.py (Web interface)
├── requirements.txt (Dependencies)
├── README.md (Full documentation)
├── QUICKSTART.md (This file)
└── sample_content.txt (Example content)
```

## 🎓 Learning Path

### Beginner (Just starting)
1. Run study_bot.py
2. Paste sample content
3. Generate summary
4. Generate 5 MCQs

### Intermediate (Getting confident)
1. Upload your own content
2. Generate detailed notes
3. Generate 15 MCQs
4. Create 7-day study plan

### Advanced (Power user)
1. Use web API
2. Batch process multiple documents
3. Export to JSON
4. Integrate with other tools

## 💡 Pro Tips

- **Tip 1**: For best MCQ quality, provide well-structured content
- **Tip 2**: Export to JSON and open in text editor for easy sharing
- **Tip 3**: Use cheat sheet as desktop wallpaper for quick revision
- **Tip 4**: Generate notes in bullet format for quick scanning
- **Tip 5**: Ask specific questions for targeted answers

## 🔗 Next Steps

- Read full [README.md](README.md) for detailed documentation
- Explore [utilities.py](utilities.py) for advanced features
- Check API endpoints in [web_app.py](web_app.py)
- Create custom study materials for your subjects

## 📞 Support

- Check README.md for detailed troubleshooting
- Review example outputs in this guide
- Test with sample_content.txt first
- Ensure content is at least 50 characters

---

**Version**: 1.0.0  
**Ready to study?** Start with: `python study_bot.py`
