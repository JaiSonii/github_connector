from src.main import create_app
    

def main():
    app = create_app()
    import uvicorn
    uvicorn.run(app)



if __name__ == "__main__":
    main()
