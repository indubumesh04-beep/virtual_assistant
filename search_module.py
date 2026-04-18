try:
    import wikipedia
    HAS_WIKI = True
except ImportError:
    HAS_WIKI = False

def do_search(query: str) -> str:
    if not HAS_WIKI:
        return "I need the wikipedia python library installed to perform searches."
    
    try:
        # Clean query if it has conversational filler
        query = query.replace("who is ", "").replace("what is ", "").replace("search for ", "")
        
        # Get a short summary
        summary = wikipedia.summary(query.strip(), sentences=2)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Your search was too broad. Did you mean {e.options[0]} or {e.options[1]}?"
    except wikipedia.exceptions.PageError:
        return "I could not find any results for that search."
    except Exception as e:
        return f"An error occurred while searching: {e}"
