# SmartGitRepo Summarization and Similarity Analysis
Summarising, Mapping, and De-duplicating Git Repositories

# Introduction
Welcome to **SmartGitRepo**, an innovative tool designed to help you manage your GitHub repositories more efficiently. By leveraging AI capabilities, SmartGitRepo generates summary of any Git repo, compares multiple repos & provides similarity scores to help you organize, map, and de-duplicate the code effortlessly.


# Key Features

1. Automated Gitub Repository Code Summarization.
2. Intellegient code analysis and comparison.
3. Similarity Analysis of Git Repositories in percentage.
3. Efficient Data Storage and Analyzer.
5. Easy steps to do initial set up & User-Friendly UI for all.
6. BTP Configuration & Integration with SAP AI Core LLMs.

# Architecture

This architecture facilitates the summarization of GitHub repositories and the analysis of their similarity based on content. It is divided into two primary services: the **Summary Service** and the **Similarity Service**. The following diagram provides a visual representation of the described workflow:

![Smart Git Repo](static/SmartGitRepo_Architecture.png)

# How SmartGitRepo Works
* **User Input:** Users provide GitHub repository URLs.
* **Summary Service:** Generates and stores summaries for the provided repositories.
* **Similarity Service:** Computes similarity scores between the repositories based on their summaries.

 ![Smart Git Repo Option](static/SmartGitRepo_UI_Option.png)

# Run Locally
Follow these steps to set up and run SmartGitRepo on your local machine:

* **Install Dependencies:**
    - `pip install -r requirements.txt`

   ![Dependencies](static/dependencies.png)

* **Configure Environment Variables:**
    - Create a .env file in the project root directory.
    - Add your credentials and configurations as mentioned in the config file.

* **Run the Application:**
    - Execute the `main.py` file to start the project.
    - Open your browser and navigate to the [local server](https://127.0.0.1:9191/).

  ![Smart GitRepo UI Access](static/SmartGitRepo_Access_UI.png)

# Benefits
* **AI Assistance for Code Management:** Chatbot solution for handling several code repositories.
* **Time & Efforts Saving:** Automates the tedious task of summarizing and comparing repositories.
* **Better Organization:** Helps you keep your projects organized and reduces redundancy.
* **Insightful Analysis:** Provides valuable insights into the relationships between your projects.
* **Onboarding Assistance:** Simplifies the onboarding process for junior developers or new team members by providing clear summaries and project overviews.
* **Enhanced Collaboration:** Facilitates collaboration with team members by offering accessible project insights and similarity metrics.
* **Project and Product Management:** Aids in managing project portfolios and product features by providing a clear understanding of project scopes and overlaps.

