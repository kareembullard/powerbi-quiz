import os
import random
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
# Read from the environment in any real deploy; the dev-only fallback below
# is not the value that was ever committed to this repo's git history.
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-only-insecure-key")

# --- Quiz Questions Data (same as before) ---
questions = [
    {
        "question": "Which Power Query feature allows you to combine rows from two tables that have the same columns?",
        "options": {"A": "Merge Queries", "B": "Append Queries", "C": "Group By", "D": "Transpose"},
        "correct_answer": "B",
        "time_limit": 20 # Note: Basic web version won't enforce time limit strictly yet
    },
    {
        "question": "In data modeling, what does 'Cardinality' refer to?",
        "options": {"A": "The number of columns in a table", "B": "The direction of the relationship filter", "C": "The uniqueness of values in related columns (e.g., 1-to-many, many-to-many)", "D": "The DAX formulas used"},
        "correct_answer": "C",
        "time_limit": 30
    },
    {
        "question": "Which DAX function is essential for changing the filter context within a calculation?",
        "options": {"A": "SUMX", "B": "FILTER", "C": "RELATED", "D": "CALCULATE"},
        "correct_answer": "D",
        "time_limit": 30
    },
    {
        "question": "TRUE or FALSE: A calculated *column* is computed row-by-row during data refresh and stored in the model.",
        "options": {"A": "TRUE", "B": "FALSE"},
        "correct_answer": "A",
        "time_limit": 20
    },
    {
        "question": "You need to visualize the proportion of sales contribution by product category. Which visual is generally BEST suited for this?",
        "options": {"A": "Line Chart", "B": "Pie Chart or Treemap", "C": "Scatter Plot", "D": "Table"},
        "correct_answer": "B",
        "time_limit": 30
    },
    {
        "question": "What is the *newer* Power BI Desktop interaction model that lets you format visuals directly on the canvas?",
        "options": {"A": "Focus Mode", "B": "Fields Pane Editing", "C": "On-Object Interaction", "D": "Visualization Pane V2"},
        "correct_answer": "C",
        "time_limit": 30
    },
    {
        "question": "You want to allow users to dynamically switch between viewing Sales by Year, Quarter, or Month in a visual using a single selection. What feature enables this?",
        "options": {"A": "Slicers with hierarchy", "B": "Field Parameters", "C": "Bookmarks", "D": "Drillthrough"},
        "correct_answer": "B",
        "time_limit": 40
    },
    {
        "question": "In the Power BI Service, which workspace role has the *fewest* permissions but can still view reports and dashboards shared within the workspace?",
        "options": {"A": "Admin", "B": "Member", "C": "Contributor", "D": "Viewer"},
        "correct_answer": "D",
        "time_limit": 30
    },
    {
        "question": "You've published a report. What's the primary way to bundle dashboards, reports, and datasets together for broad distribution to end-users in the Power BI Service?",
        "options": {"A": "Sharing direct links to reports", "B": "Publishing a Power BI Dataset", "C": "Creating and Publishing a Power BI App", "D": "Emailing PBIX files"},
        "correct_answer": "C",
        "time_limit": 40
    },
    {
        "question": "Which DAX function family is specifically designed for calculations involving dates, like Year-to-Date (YTD) or comparing to the previous period?",
        "options": {"A": "Text Functions", "B": "Logical Functions", "C": "Time Intelligence Functions (e.g., TOTALYTD, SAMEPERIODLASTYEAR)", "D": "Information Functions"},
        "correct_answer": "C",
        "time_limit": 30
    },
        {
        "question": "What Power Query operation would you use to combine columns from two tables based on a common key column (like SQL JOIN)?",
        "options": {"A": "Append Queries", "B": "Merge Queries", "C": "Combine Files", "D": "Reference Query"},
        "correct_answer": "B",
        "time_limit": 30
    },
    {
        "question": "TRUE or FALSE: Sensitivity labels in Power BI help classify and protect sensitive data even when exported.",
        "options": {"A": "TRUE", "B": "FALSE"},
        "correct_answer": "A",
        "time_limit": 20
    },
    {
        "question": "Which Power BI component is used to write DAX formulas?",
        "options": {"A": "Power Query", "B": "Power BI Desktop (Model/Report View)", "C": "Power BI Service", "D": "Data Gateway"},
        "correct_answer": "B",
        "time_limit": 15
    },
    {
        "question": "The \"Key Influencers\" visual helps you understand...",
        "options": {"A": "Data lineage", "B": "Refresh schedules", "C": "What factors drive a specific metric or outcome", "D": "User access patterns"},
        "correct_answer": "C",
        "time_limit": 30
    },
    {
        "question": "When optimizing a Power BI model, what is the generally recommended schema design?",
        "options": {"A": "Snowflake Schema", "B": "Flat Table (One big table)", "C": "Star Schema (Fact table surrounded by Dimension tables)", "D": "Parent-Child Hierarchy"},
        "correct_answer": "C",
        "time_limit": 40
    }
]


@app.route('/')
def start():
    """Displays the start page and initializes the quiz."""
    quiz_questions = questions[:]
    random.shuffle(quiz_questions)
    session['questions'] = quiz_questions
    session['score'] = 0
    session['q_index'] = 0
    session['feedback'] = {} # To store feedback for the last question
    return render_template('start.html')

@app.route('/question')
def question():
    """Displays the current question."""
    if 'q_index' not in session or 'questions' not in session:
        return redirect(url_for('start')) # Redirect if session is lost

    q_index = session['q_index']
    quiz_questions = session['questions']
    feedback = session.get('feedback', {}) # Get feedback from previous answer

    if q_index < len(quiz_questions):
        current_question = quiz_questions[q_index]
        if 'feedback' in session:
             session.pop('feedback', None)

        return render_template('question.html',
                               question=current_question,
                               q_number=q_index + 1,
                               total_questions=len(quiz_questions),
                               score=session['score'],
                               feedback=feedback) # Pass feedback to template
    else:
        return redirect(url_for('results'))

@app.route('/answer', methods=['POST'])
def answer():
    """Processes the submitted answer."""
    if 'q_index' not in session or 'questions' not in session:
        return redirect(url_for('start'))

    q_index = session['q_index']
    quiz_questions = session['questions']

    if q_index < len(quiz_questions):
        user_answer = request.form.get('answer')
        correct_answer = quiz_questions[q_index]['correct_answer']
        is_correct = user_answer == correct_answer
        feedback_data = {
            'correct': is_correct,
            'user_answer': user_answer,
            'correct_key': correct_answer,
            'correct_text': quiz_questions[q_index]['options'][correct_answer]
        }

        if is_correct:
            session['score'] = session.get('score', 0) + 1

        session['feedback'] = feedback_data # Store feedback for next page view
        session['q_index'] = q_index + 1
        session.modified = True # Important: Mark session as modified

    return redirect(url_for('question'))


@app.route('/results')
def results():
    """Displays the final results."""
    if 'score' not in session or 'questions' not in session:
        return redirect(url_for('start'))

    score = session.get('score', 0)
    total = len(session.get('questions', []))
    return render_template('results.html', score=score, total=total)

if __name__ == '__main__':
    app.run(debug=True)
