from agents.supervisor_agent import SupervisorAgent

if __name__ == "__main__":
    # if __name__ == "__main__" means: only run this block when
    # you directly execute this file (not when it's imported)
    # This is a Python best practice — always use it in main.py
    
    supervisor = SupervisorAgent()
    
    # Replace this with any paragraph you want to test
    sample_text = """
    Climate change is causing significant disruptions to global weather patterns.
    Rising greenhouse gas emissions have increased average temperatures worldwide,
    leading to more frequent and severe droughts, floods, and storms. Scientists
    warn that without urgent reduction in carbon emissions, the effects will
    become irreversible within the next two decades, threatening food security,
    coastal cities, and biodiversity across the planet.
    """
    
    result = supervisor.run(sample_text)
    print(result)
