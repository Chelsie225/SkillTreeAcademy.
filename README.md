# SkillTreeAcademy

 
Table of Contents
Abstract:	2
Objectives:	3
Class/Block/Design diagram:	3
Program Structure, Workflow, and Logic	4
Contribution Plan – each member’s roles and responsibilities [TBD]:	5

 
Abstract:
The Skill Tree is an interactive, user friendly, lesson and quiz-based learning application aiming to teach different topics. We recognize that gaming is a major part in all students’ lives. Our program integrated game design elements to teach important subjects such as financial management, Astronomy, Mathematics, etc.
We will be using different data structures such as linked lists and graphs to organize and utilize the user’s data. Subjects are represented as interconnected “Bubbles” with progress levels that represent completion. Each subject contains a series of lessons that guide users through progressive learning paths, unlocking new content as previous lessons are completed. Data we will collect can range from lesson progress, to game scores, further expanding as need.
The program is developed in Python, using PyCharm as our coding environment. PyCharm supports resources such as Tkinter and PyQt6, that will be used for graphical user interface. PyCharm will also be used as our backend.

 
Goal: 
-	Learn about different data structures and their real-world applications through the development of this project. 
-	Utilize the vast open resources to help bring the project to life. Such as UI/UX packages like PyQt6, Tkinter, etc.
-	Learn how to efficiently organize backend logic handling program functionality
Objectives: 
Combining education and gaming to help students and eager learners master topics of their choosing.

Class/Block/Design diagram:
 
 
Program Structure, Workflow, and Logic
1.	Subjects are the overarching structures in the project. They are displayed as bubbles on the menu page and will be named Astronomy, Finance, Math, etc. Each bubble has a progress meter to show the completion percentage of the lessons within.
a.	Method 1: subjectSelected opens the page of topics/planets corresponding to the subject when its bubble is clicked by the user.
b.	Method 2: subjectCompletionPercentage calculates the user’s completion rate in a certain subject by averaging the completion percentages of all the topics/planets within. This value is then used to accurately display the progress meter in the bubble.
2.	Topics/Planets are the first-level substructures under subjects. They are linked lists of lessons, and they are also displayed as bubbles with progress meters. The user starts with the first lesson in the topic/planet. The current lesson is stored based on how many have been completed, and the user only moves to the next lesson if they have finished the previous ones.
a.	Method 1: topicSelected opens the user’s current lesson in the associated topic/planet when its bubble is clicked.
b.	Method 2: getCurrentLesson iterates through the linked list of lessons until it gets to a lesson the user hasn’t finished. This is indicated by the “done” attribute of the lesson class. Used by Method 1: topicSelected.
c.	Method 3: topicCompletionPercentage calculates the user’s completion rate in a certain topic/planet by taking the proportion of lessons marked as done to the number of lessons in the topic/planet. This value is then used to accurately display the progress meter in the bubble.
3.	Lessons are the second-level substructures with which the user interacts. Lessons will be their own class because they need to contain information for the user to learn, a weighted completion score, and (optionally) later a quiz section to test knowledge.
a.	Attribute 1: boolean done indicates whether a lesson is finished or not. This flag is set to true when the user clicks the button at the end of the lesson indicating that they’ve read the material and answered the quiz questions. Lessons which are done contribute their score value to the total.
b.	Attribute 2: int scoreWeight holds how valuable a lesson’s information is towards the global variable keeping the user’s learning score. This value will be different between lessons based on their difficulty.
c.	Attribute 3 (optional): string quizQuestion contains the quiz question associated with the lesson.
d.	Attribute 4 (optional): list answerChoices contains four answer choices to the quiz question in the format of a four-answer multiple choice question. The contents are tuples of the form (answer choice, T/F). Three of the answers will be false and one will be true, and both the done and scoreWeight attributes are affected by whether the user picks the correct answer or not.

Contribution Plan – each member’s roles and responsibilities [TBD]:
Main tasks:
-	UI/UX for start page: Yuli
-	UI/UX for page 1 (progress bubbles of each subject): Yuli
-	Space Subject (page 2): Zainab
o	UI/UX: the planets and their progress
o	Lessons for each planet
o	Lesson progress for each planet
-	Back end: Noam and Chelsie
o	Internal logic: classes, methods, and attributes for subjects/topics/planets/lessons
o	Functionality of interactive elements (mouse clicks, hovers, etc.)
o	If time permits and/or it becomes necessary, database for storing user progress in between sessions 
-	Overall subject progress (back to page 1)

