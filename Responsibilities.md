Responsibilities – Team Backend Forge
Short version: everyone has a job, every job has an owner, and every owner has a backup for when life happens.

Roles

Nandan Hanumanthappa Veena – Project Leader and DevOps Specialist

Coordinates the team, keeps the board and milestones up to date, and tracks everyone's output (kindly, but consistently)
Owns project infrastructure, version control rules and the GitLab repository setup
Builds and maintains CI/CD pipelines and containerization
Applies DevOps and DevSecOps practices (secrets handling, dependency and security checks)


Antu Das – Backend Specialist

Designs the backend architecture and the pet's state model (hungry, happy, sleepy, dramatic)
Implements core application logic, APIs and data processing
Integrates the core functionality so the pieces actually fit together


Telman Hashimazade – Backend Specialist

Implements backend components (timers, events, time-based changes)
Handles saving and loading the pet's data, so it survives a restart
Supports testing and keeps the code clean and maintainable


Chao Zhiyu – Quality Assurance (QA) Engineer

Writes the test plan and test cases
Runs functional, edge-case and regression testing (the "what if I feed it 500 times in a row" department)
Reports bugs as GitLab issues and verifies the fixes
Is responsible for overall software quality


Ownership table



Area
Owner
Backup




Team coordination and progress tracking
Nandan
Antu


GitLab setup (group, issues, labels, milestones, board)
Nandan
Antu


Version control rules and merge request process
Nandan
Telman


CI/CD pipeline
Nandan
Antu


Containerization (Docker)
Nandan
Telman


DevSecOps (secrets, dependency and security checks)
Nandan
Chao


Backend architecture and pet state model
Antu
Telman


Core logic and APIs
Antu
Telman


Data processing
Antu
Telman


System components (timers, events)
Telman
Antu


Data storage and loading
Telman
Antu


CLI interface and commands
Antu
Telman


Test plan and test cases
Chao
Telman


Functional, edge-case and regression testing
Chao
Telman


Bug reporting and verification
Chao
Antu


Documentation (README, wiki)
Telman
Nandan


Milestone demo preparation
Nandan
All members




How we work together


Tracking: Every task is a GitLab issue with an assignee, labels and a milestone. The project leader checks
the board twice a week and gently asks "how is it going?" when something stays in one column too long.

Merge requests: Nobody merges their own changes. At least one other member reviews, and QA verifies before
a bug is closed.

Commits: Everyone commits their own work, so the history shows who did what.

Communication: Our team group chat. If you're stuck, say so early and add the status:blocked label. A
blocker mentioned on Thursday is better than a surprise on Friday.

Meetings: Weekly on Tuesdays at 14:00, plus a quick check-in before each milestone demo.

Definition of done: The change is merged, the tests pass, the issue is closed, and any needed documentation
is updated.

If someone is unavailable: The backup owner steps in, and the project leader reassigns the issue on the board.