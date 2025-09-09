# Safe version: just echo the input instead of running it
def run_user_code(user_input):
    return f"You entered: {user_input}"

if __name__ == "__main__":
    code = input("Enter code to run: ")
    print(run_user_code(code))
