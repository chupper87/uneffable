from fastapi import FastAPI
from uneffable.api.routes.hello_world import router as hello_world_router


app = FastAPI()


app.include_router(hello_world_router)


def main() -> None:
    print("Hello from uneffable!")


# A comment
if __name__ == "__main__":
    main()
