# Project Overview
In short, in this project you will:

1. Create a simple software product in five 2-week long iterations.
2. Choose among 3 different product domain ideas.
3. Focus on the things around the software itself, for example testing, documentation, and processes.
4. Work in a group.

Details are found below in more text.

## 1. Introduction
During the Software Engineering course in the Fall 2024 term, you will develop a software system in a group of students. The **focus of the project** is on using a specified process throughout the project duration, and to use systematic software engineering practices.

Due to the short course duration, the project covers some parts of software engineering more than others. Specifically, we will use an agile process close to Scrum, and write automated unit tests for our code. In addition, the **first sprint** will have a focus on requirements and modelling, while **later sprints** will have elements of implementation, software architecture and design.

Since it is likely that you interact with people you do not know, we will be following a code of conduct in this project. As a first step, read the Code of Conduct: **<https://gitlab.com/grischal/hugb2024template/-/blob/main/code-of-conduct.md>**.

The rest of this document describes the process we will be following in Section 2, the overall project domain in Section 3, the technical constraints in Section 4, and details on our use of git in Section 5.

## 2. Process
Each sprint is **2 weeks** long. You start working on the project in the first lab session. **Deadlines** for each sprint are always the evening before the lab session that starts the next sprint. To avoid misunderstandings, the deadlines will be stated both on the sprint instructions and on Canvas.

Since we have not covered the Processes module until the middle of the first sprint, the process in Sprint 1 is not as strict as later on. From Sprint 2 on, we will however have a fixed way of working. This will be described in the Sprint 2 description. Throughout the project, your TA will serve as a Product Owner (PO). That is, they are your **customer representative** and have final decision power over what will be implemented.

**The weekly Lab/Dæmatímar slots** will be used to meet your TA. At the beginning of each sprint, you will do planning together with the TA. After each sprint, you will discuss your reflections and plan for the coming sprint with the TA during the lab session. Make sure to prepare, so that you cover all relevant information during your meeting. It is your responsibility as a team to run the meetings and ask relevant questions.

## 3. Project Domain

Each group will choose a project domain among three pre-defined topics. These are:

1. **KnockOff**: A software system that allows to integrate various existing platforms for discounts (e.g., 2 for 1 offers, percentage discounts). Various personalisation features can be used to tailor every users' shopping experience. Examples are favourite locations and/or shops, recommendations based on social media data, or advanced filters.
2. **Meet4Real**: Moving to a new city? Changing countries? Alone in the big city? Use Meet4Real to get to know new people, meet up, connect. No dating, just friends!
3. **ITinerary**: Upgrade existing itineraries: Be it the next travel, a city visit, or daily chores, plan complex itineraries and benefit from advanced recommendations. The possibilities are endless.

Your system will be purely on the **backend/business logic** level. That is, functionality will be offered as functions that can be called programmatically, e.g., through an API. **Frontend/graphical client programming will not be part of this course**.

Within the technical constraints defined in the next section, you are free to decide how things are implemented and you will decide together with your TA what features or functionality are most important. However, you should not expect the TA to give you the list of functions to focus on. Instead, it is part of your task to reach out to stakeholders, brainstorm, or use other means to come up with potential user stories for a variety of tasks surrounding the chosen domain.

**Documentation** is a very important part of the system as well, since it is expected to be evolved and maintained over a long period of time, potentially by other developers. During the project, other groups will also look at your code and all other artefacts you produce, so keep that in mind when creating them.

## 4. Technical Constraints
There are a number of practical technical constraints we impose:
- You have to use python 3.*.- You have to use the unittest library for writing unit tests.
- You have to use the coverage library for calculating test coverage and generating coverage reports.- You have to use Python docstrings for documentation.- Extra libraries/frameworks are not permitted, unless specified in later sprints or granted by your TA/the instructor.
You must follow all of these constraints. **If in doubt, check with your TA.**

## 5. Git Usage
In order for the work in groups to be successful and to avoid conflicts, there are a few rules that we will use regarding the usage of git. They are:

1. Never push directly to main/master. Instead, use your own branches and create merge requests when ready.
2. Never merge with conflicts. Resolve the conflicts before merging.
3. Always review merge requests carefully. 
4. Always assign yourself to a task and do not remove someone from a task without their approval or discussion.

If you are new to git, or inexperienced, we suggest consulting the GitLab git cheatsheet at **<https://about.gitlab.com/images/press/git-cheat-sheet.pdf>** or search for more elaborate tutorials.