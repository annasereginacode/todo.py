# CONTRIBUTION.md

## Open Source Contribution Reflection

### What I Contributed

For this project, I contributed a pytest test suite to the open source repository `todo.py`, a command-line todo list manager written in Python.

The original project contained doctest examples in function docstrings but did not include a dedicated pytest test suite. I created automated tests for the core functionality of the application, including:

- Adding tasks to the now, soon, later, and maybe lists
- Deleting tasks from different positions
- Listing tasks with different parameters
- Retrieving the current task
- Handling empty task lists
- Flattening nested lists
- Writing tasks to a YAML file and loading them back

I also added parameterized tests for functions that required multiple test cases. In total, I created 27 passing pytest tests that cover the main business logic of the application.

### Process

I began by forking the original repository and creating a feature branch named `pytest-tests`.

Next, I reviewed the source code and identified the functions that would benefit most from automated testing.
I examined the existing doctest examples and converted many of those scenarios into pytest tests.

My testing approach was incremental. I first created simple tests that verified the primary behavior of each function. 
After establishing a baseline test suite, I used coverage reports to identify untested code paths and edge cases.

I then expanded the test suite by adding additional scenarios where appropriate. For functions that required testing multiple inputs and outputs, I used pytest parameterization to reduce duplication and make the tests easier to maintain. This approach helped me improve coverage while keeping the test code organized and readable.

I used the coverage tool (`pytest --cov=todo --cov-report=term-missing`) to identify which parts of the code were covered by my test suite and which areas still lacked tests.

When I was unsure how a function behaved, I used the Python interpreter to run functions interactively with different inputs and observe the results. This helped me understand the program logic before writing automated tests.

I used the following tools during development:

- Python
- pytest
- pytest parameterization
- Git and GitHub
- Visual Studio Code
- Terminal commands for running tests and measuring coverage

I committed my work incrementally with descriptive commit messages as I added tests for each function.

### Challenges

One challenge was setting up the development environment because the repository depended on an older PyYAML version that was not compatible with my Python installation. 
I resolved this issue by updating the dependency to a newer version that supported my environment.

Another challenge was understanding some of the list manipulation logic used by the `delete_task` function. 
To verify the behavior, I experimented with different inputs in the Python interpreter and then created parameterized tests to cover multiple deletion scenarios.

I also learned how to use pytest fixtures such as `tmp_path` to test file persistence without creating permanent files.

### Learning

This project helped me better understand how developers contribute to open source projects.

It was interesting to apply the skills I learned throughout this course in a more realistic project setting. Instead of following a specific assignment step by step, I had to decide which tools and techniques would be most useful for each problem I encountered. This project gave me an opportunity to combine different skills, such as Git, pytest, coverage analysis, and debugging, into my own workflow and use them together to complete a meaningful contribution.

Some of the new things I learned were:

- Working with a forked repository
- Testing file operations safely using temporary files

I also gained experience reading and understanding someone else's code before making improvements.

This project also showed me how valuable good documentation and docstring examples can be. The existing doctest examples helped me understand the expected behavior of the functions and provided a useful starting point for creating automated pytest tests. It demonstrated how clear documentation can make a codebase easier for other developers to understand and contribute to.

### Future Work

There are several opportunities for future improvement.

Additional tests could be created for:

- Command-line argument parsing (`get_args`)
- The `main()` function
- Output formatting functions such as `pretty_print` and `ugly_print`

The project’s dependencies could also be reviewed and updated periodically to ensure compatibility with newer Python versions. 
While working on this project, I encountered an issue with an older PyYAML dependency that required an update before the project could be installed successfully in my environment.
