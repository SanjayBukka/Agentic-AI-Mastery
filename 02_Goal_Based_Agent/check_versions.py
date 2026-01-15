import sys, traceback

def try_imports():
    try:
        import langchain
        print('langchain', langchain.__version__)
    except Exception:
        print('langchain import failed')
        traceback.print_exc()
    try:
        import langchain_community
        print('langchain_community', getattr(langchain_community, '__version__', 'unknown'))
    except Exception:
        print('langchain_community import failed')
        traceback.print_exc()
    try:
        import langchain_google_genai
        print('langchain_google_genai', getattr(langchain_google_genai, '__version__', 'unknown'))
    except Exception:
        print('langchain_google_genai import failed')
        traceback.print_exc()
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        print('ChatGoogleGenerativeAI OK')
    except Exception:
        print('ChatGoogleGenerativeAI import failed')
        traceback.print_exc()
    try:
        from langchain.agents import initialize_agent, Tool, AgentType
        print('initialize_agent import OK')
    except Exception:
        print('initialize_agent import failed; available in langchain.agents:')
        try:
            import langchain.agents as a
            names = [n for n in dir(a) if not n.startswith('_')]
            print(names)
        except Exception:
            traceback.print_exc()

if __name__ == '__main__':
    try_imports()
