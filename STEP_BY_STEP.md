╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                   📖 STUDY BOT - COMPLETE SETUP GUIDE                       ║
║                                                                              ║
║                     Step-by-Step Instructions to Run                        ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝


PREREQUISITES
═════════════════════════════════════════════════════════════════════════════════

Before starting, make sure you have:

1. ✅ Python 3.8 or higher installed
   → Check: Open PowerShell and type: python --version
   → If not installed: Download from https://www.python.org/downloads/

2. ✅ Internet connection (for first-time dependency installation)

3. ✅ Text editor or IDE (VS Code, PyCharm, etc.)

4. ✅ Project folder at: d:\4 sem\study_bot\


STEP 1: VERIFY PYTHON INSTALLATION
═════════════════════════════════════════════════════════════════════════════════

Action: Check if Python is installed and working

1. Open PowerShell (Windows Terminal)
2. Type the command:
   
   python --version

Expected Output:
   Python 3.8.0  (or higher version)

If you see an error, Python is not installed or not in PATH
→ Install from: https://www.python.org/downloads/


STEP 2: NAVIGATE TO PROJECT DIRECTORY
═════════════════════════════════════════════════════════════════════════════════

Action: Open the Study Bot folder in terminal

1. Open PowerShell
2. Type the command:
   
   cd d:\4 sem\study_bot

3. Press Enter

Expected Output:
   PS d:\4 sem\study_bot>

✅ You're now in the project directory


STEP 3: CREATE VIRTUAL ENVIRONMENT (RECOMMENDED)
═════════════════════════════════════════════════════════════════════════════════

Action: Create an isolated Python environment (optional but recommended)

1. In PowerShell, type:
   
   python -m venv venv

2. Press Enter and wait for completion (30 seconds)

Expected Output:
   (No output means success)

What this does:
   → Creates a virtual environment folder named "venv"
   → Isolates project dependencies


STEP 4: ACTIVATE VIRTUAL ENVIRONMENT
═════════════════════════════════════════════════════════════════════════════════

Action: Activate the virtual environment

1. In PowerShell, type:
   
   venv\Scripts\activate

2. Press Enter

Expected Output:
   (venv) PS d:\4 sem\study_bot>
   
   Notice: "(venv)" appears before the path

✅ Virtual environment is now active


STEP 5: INSTALL DEPENDENCIES
═════════════════════════════════════════════════════════════════════════════════

Action: Install all required Python packages

1. Make sure you're in the project directory
   
   Current: PS d:\4 sem\study_bot>

2. Type the command:
   
   pip install -r requirements.txt

3. Press Enter and wait (1-2 minutes)

Expected Output:
   Successfully installed requests flask flask-cors python-dotenv PyPDF2 nltk
   
   (Shows all installed packages)

What this does:
   → Downloads and installs Flask (web framework)
   → Installs all other dependencies
   → Prepares the application


STEP 6: VERIFY INSTALLATION
═════════════════════════════════════════════════════════════════════════════════

Action: Test if everything installed correctly

1. Type the command:
   
   python test_studybot.py

2. Press Enter and wait for tests to complete (1 minute)

Expected Output:
   ✅ PASS: Basic Loading
   ✅ PASS: Summarization
   ✅ PASS: MCQ Generation
   ... (10 tests total)
   
   Success Rate: 100%
   🎉 ALL TESTS PASSED!

⚠️ If tests fail:
   → Check Python version (should be 3.8+)
   → Check all files are present
   → Try reinstalling: pip install -r requirements.txt --force-reinstall


STEP 7: START THE WEB SERVER
═════════════════════════════════════════════════════════════════════════════════

Action: Run the Study Bot web application

1. Make sure you're in the correct directory:
   
   Current: (venv) PS d:\4 sem\study_bot>

2. Type the command:
   
   python web_app.py

3. Press Enter

Expected Output:
   * Running on http://127.0.0.1:5000
   * Press CTRL+C to quit
   * Restarting with reloader
   * Debugger is active!

✅ Server is now running!

Keep this terminal window OPEN - it must stay running while using the app


STEP 8: OPEN IN BROWSER
═════════════════════════════════════════════════════════════════════════════════

Action: Access the Study Bot web interface

1. Open a web browser (Chrome, Firefox, Edge, Safari)

2. Go to the address bar and type:
   
   http://localhost:5000

3. Press Enter

Expected Output:
   ✅ Study Bot web interface appears
   ✅ You see the upload form
   ✅ All tabs are visible (Summary, Notes, MCQs, etc.)

🎉 Application is now running!


STEP 9: UPLOAD STUDY MATERIAL
═════════════════════════════════════════════════════════════════════════════════

Action: Upload content to Study Bot

1. In the left panel, find the "Upload Content" section

2. Paste your study material in the text area
   
   Example: "Machine Learning is a subset of AI..."
   
   Requirement: At least 50 characters

3. Click the "Upload Content" button

4. Wait for confirmation

Expected Output:
   ✅ Content loaded! [number] words, [number] sentences

✅ Content is now loaded


STEP 10: GENERATE STUDY MATERIALS
═════════════════════════════════════════════════════════════════════════════════

Action: Generate different types of study materials

OPTION A: Generate Summary
──────────────────────────
1. Click the "📊 Summary" tab
2. Select length (Short / Medium / Detailed)
3. Click "Generate Summary" button
4. Wait for output
5. View summary in the output area

OPTION B: Generate Study Notes
──────────────────────────────
1. Click the "📝 Notes" tab
2. Select format (Bullet / Detailed / Outline)
3. Click "Generate Notes" button
4. Wait for output
5. View notes in the output area

OPTION C: Generate MCQs
──────────────────────
1. Click the "❓ MCQs" tab
2. Set number of questions (5-50)
3. Click "Generate MCQs" button
4. Wait for output
5. View all MCQs with answers and explanations

OPTION D: Generate Cheat Sheet
─────────────────────────────
1. Click the "📄 Cheat Sheet" tab
2. Click "Generate Cheat Sheet" button
3. Wait for output
4. View quick reference guide

OPTION E: Generate Study Plan
─────────────────────────────
1. Click the "📅 Study Plan" tab
2. Set number of days (1-30)
3. Click "Generate Study Plan" button
4. Wait for output
5. View personalized study schedule

OPTION F: Get Answers
───────────────────
1. Click the "🎯 Q&A" tab
2. Type your question in the input field
3. Click "Get Answer" button
4. View answer from your content

OPTION G: View Statistics
────────────────────────
1. Click the "📈 Statistics" tab
2. Click "Calculate Statistics" button
3. View content analytics


STEP 11: EXPORT MATERIALS
═════════════════════════════════════════════════════════════════════════════════

Action: Save and download your materials

OPTION A: Download as JSON
──────────────────────────
1. Scroll to bottom and find "Export & Download" section
2. Click "Export as JSON" button
3. File downloads automatically: study-bot-YYYY-MM-DD.json
4. Check Downloads folder

OPTION B: Copy to Clipboard
──────────────────────────
1. Generate the content you want (Summary, Notes, etc.)
2. Click "Copy to Clipboard" button
3. Open any text editor (Notepad, Word, Google Docs)
4. Paste (Ctrl+V)

OPTION C: Print
──────────────
1. Click "Print" button
2. Choose printer
3. Adjust settings if needed
4. Click "Print"


STEP 12: USE DARK MODE (OPTIONAL)
═════════════════════════════════════════════════════════════════════════════════

Action: Toggle between light and dark themes

1. Find the moon/sun icon in the top-right corner
2. Click the icon
3. Theme switches instantly
4. Preference is saved automatically


STEP 13: TRY WITH SAMPLE CONTENT
═════════════════════════════════════════════════════════════════════════════════

Action: Test with example material

If you don't have content to test with:

1. In the left panel, paste this sample content:

   Machine Learning is a subset of Artificial Intelligence that enables 
   systems to learn and improve from experience without being explicitly 
   programmed. It focuses on developing algorithms that can access data 
   and use it to learn for themselves. Types include supervised learning 
   where algorithms learn from labeled data, unsupervised learning where 
   patterns are discovered from unlabeled data, and reinforcement learning 
   where algorithms learn through interaction with an environment.

2. Click "Upload Content"
3. Try all the features
4. Experiment with different options


STOPPING THE APPLICATION
═════════════════════════════════════════════════════════════════════════════════

Action: Stop the Study Bot server

1. Go to PowerShell window running the server
2. Press: Ctrl+C
3. Confirm if prompted: Y

Expected Output:
   Quitting...
   
   (venv) PS d:\4 sem\study_bot>

✅ Server stopped

To restart:
   python web_app.py


USING COMMAND-LINE VERSION
═════════════════════════════════════════════════════════════════════════════════

Alternative: Run CLI version instead of web interface

1. In PowerShell, type:
   
   python study_bot.py

2. Press Enter

3. You'll see a menu:
   
   1. Load Content from File
   2. Paste Content Directly
   3. Generate Summary (Short)
   ... and more options

4. Enter the number of your choice and press Enter

5. Follow prompts


TROUBLESHOOTING
═════════════════════════════════════════════════════════════════════════════════

PROBLEM 1: "python command not found"
SOLUTION:
   → Python not installed or not in PATH
   → Install Python from https://www.python.org/downloads/
   → Check "Add Python to PATH" during installation
   → Restart PowerShell

PROBLEM 2: "ModuleNotFoundError: No module named 'flask'"
SOLUTION:
   → Dependencies not installed
   → Run: pip install -r requirements.txt
   → Make sure you're in the correct directory

PROBLEM 3: "Address already in use"
SOLUTION:
   → Port 5000 is already running
   → Option A: Close other applications using port 5000
   → Option B: Edit web_app.py and change port to 5001
   → Try: python web_app.py

PROBLEM 4: "Page not found" (http://localhost:5000)
SOLUTION:
   → Make sure web server is running
   → Check PowerShell for errors
   → Try refreshing browser (F5)
   → Check if you're using http:// not https://

PROBLEM 5: "Content too short" message
SOLUTION:
   → Paste at least 50 characters
   → The example content above should work

PROBLEM 6: Tests fail
SOLUTION:
   → Check Python version: python --version
   → Should be 3.8 or higher
   → Reinstall dependencies: pip install -r requirements.txt --force-reinstall
   → Try again: python test_studybot.py


QUICK REFERENCE - 5 MINUTE SETUP
═════════════════════════════════════════════════════════════════════════════════

For experienced users - quick setup:

$ cd d:\4 sem\study_bot
$ pip install -r requirements.txt
$ python web_app.py

Then open: http://localhost:5000

Done!


QUICK REFERENCE - COMMANDS
═════════════════════════════════════════════════════════════════════════════════

Check Python version:
$ python --version

Navigate to project:
$ cd d:\4 sem\study_bot

Activate virtual environment:
$ venv\Scripts\activate

Install dependencies:
$ pip install -r requirements.txt

Run tests:
$ python test_studybot.py

Start web server:
$ python web_app.py

Run CLI version:
$ python study_bot.py

Stop server:
Ctrl+C


FULL WORKFLOW SUMMARY
═════════════════════════════════════════════════════════════════════════════════

1. Open PowerShell
2. Navigate: cd d:\4 sem\study_bot
3. Activate env: venv\Scripts\activate
4. Install deps: pip install -r requirements.txt
5. Test: python test_studybot.py
6. Run server: python web_app.py
7. Open browser: http://localhost:5000
8. Paste content
9. Generate materials
10. Export results
11. Stop server: Ctrl+C


GETTING HELP
═════════════════════════════════════════════════════════════════════════════════

Documentation Files:
→ README.md - Complete documentation
→ QUICKSTART.md - Quick start guide
→ FRONTEND_README.md - Web interface guide
→ INSTALL.md - Installation troubleshooting

Browser Console (for debugging):
1. Press F12 in browser
2. Click "Console" tab
3. See any errors or logs

Server Logs:
1. Check PowerShell window
2. Errors appear there
3. Look for stack traces


NEXT STEPS
═════════════════════════════════════════════════════════════════════════════════

After Setup:

1. ✅ Experiment with different content
2. ✅ Try all tabs and features
3. ✅ Export in different formats
4. ✅ Use dark mode
5. ✅ Share results with others
6. ✅ Integrate with your workflow


YOU'RE ALL SET!
═════════════════════════════════════════════════════════════════════════════════

Your Study Bot is ready to use. Follow the steps above and you'll be:

✅ Running the application
✅ Uploading study materials
✅ Generating summaries
✅ Creating MCQs
✅ Making study notes
✅ Exporting results

Happy Learning! 📚🎓

═════════════════════════════════════════════════════════════════════════════════

For detailed help, see:
→ README.md (full documentation)
→ QUICKSTART.md (5-minute start)
→ FRONTEND_README.md (web interface)

Questions? Check the troubleshooting section above!

═════════════════════════════════════════════════════════════════════════════════

Version: 1.0.0
Last Updated: January 23, 2026
Status: ✅ Ready to Use
