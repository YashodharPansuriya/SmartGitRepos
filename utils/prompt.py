from pathlib import Path
PROJECT_ROOT_DIR = Path(__file__).parent.parent

# Prompt
map_template = """
            Provide a general overview of the following documents:
            {docs}
            Helpful Answer:
            """

reduce_template = """
            Combine the following summaries into a comprehensive overview of the repository:
            {docs}
            Final Summary:
            """
            
final_prompt_template = """Combine the following summaries into a cohesive paragraph overview of the repository:
            {summaries}  
            You are a smart and intelligent system and today you are supposed to summarize the github repository when given a 
            github url as an input. Please consider the points mentioned below and the example while generating the response. 
            
            The overview should include:
            - The general purpose of the repository
            - What the repository is about
            - Potential use cases
            - General usefulness 
            - No need to include each every technical detail or each and every file. Just give the overview in general. 
           
            Here is an example of the desired format:
            input url = https://github.com/PansuriyaMaulik/SmartContactManagerSystem
            
            one_shot_example =
            The SmartContactManagerSystem repository is a comprehensive project designed to build a smart contact management application 
            leveraging several advanced technologies, including Spring Boot, Spring MVC, Spring Data JPA, MySQL,
            Spring Security, validation mechanisms, and Devtools. This application aims to provide users with a 
            robust platform for managing their contacts efficiently. It offers a user-friendly interface for adding, 
            retrieving, updating, and deleting contact information securely. The use of Spring Security ensures that 
            the application is secure, while Spring Data JPA and MySQL provide efficient data management capabilities.
            This project is particularly useful for individuals and businesses that require an organized, secure, and 
            efficient way to handle large volumes of contact information. Key features include seamless integration with 
            Spring Boot for efficient setup, Spring MVC for a scalable web application framework, Spring Data JPA for easy database interactions, 
            and MySQL for reliable data storage. Additionally, Spring Security adds a crucial layer of protection for sensitive contact information, 
            while validation mechanisms ensure data integrity, and Devtools enhance the development experience with features like automatic restarts and live reload.

            Please note that there is no need to explain too much for each and every file with the every technical details. 
            The summary should be understandable to programmers as well as non-programmers and I don't want the file names in the summary"""