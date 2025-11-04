import math
"""

Year 1 Python — Modular Assessment (Student Template)


INSTRUCTIONS

- Work in this single file. Each exercise has its own function: ex01() … ex14().

- Read the docstring under each function for the prompt, constraints, and tasks evaluated.

- Write your code where it says TODO. Do not delete the function headers or docstrings.

- Use descriptive variable names and add brief comments where useful.

- When finished, run the file and verify each exercise works as specified.

- Commit and push to a PUBLIC GitHub repo.


NOTE

- If an exercise asks for input, make your function handle that input and print the required output.

- Keep each exercise independent; do not rely on global state from other exercises.
"""


# ---------- Exercise 1 ----------



def ex01():
    """

    Exercise 1 — Basic I/O & Variables

    Prompt: Ask the user for their first name and their age. Print: "Hello, <name>! Next year you will be <age+1>."

    Constraints:

      - Use input() and print().

      - Convert age to int before adding.

    Evaluates tasks: 3, 4
    """

    # TODO: Implement per prompt

    Name = input("Please put in your name: ")

    Age = int(input("Please input your name and make sure its a number: "))

    print(f"Good morning, good night, or good afternoon {Name} you may be {Age} now but next year you will be {Age + 1}.")


# ---------- Exercise 2 ----------


def ex02():
    """
    Exercise 2 — Arithmetic, Type Conversion, Rounding
    Prompt: Ask for a price (float) and a quantity (int). Compute subtotal, 6% tax, and total. Display each on its own line, rounded to two decimals.
    Constraints:
      - Use round(value, 2) for display.
      - Use only numeric operators (+ - * /).
    Evaluates tasks: 5, 6
    """
    price = float(input("Please anter the price of the item (note dont use the $ sign): "))
    quantity = int(input("And how many are there: "))
    subtotal = price * quantity
    print(f"Your subtotal is ${subtotal}")
    tax = subtotal * 0.06
    print(F"Your tax amount is ${int(tax)}")
    total = subtotal + int(tax)
    print(f"In total the price is ${total}")

    

# ---------- Exercise 3 ----------


def ex03():
    """
    Exercise 3 — String Methods & Formatting
    Prompt: Input a full name like "  aLeX JoRdan  ". Output lines for:
      - Cleaned full name in title case (no extra spaces)
      - First and last name with no leading or trailing spaces in UPPER CASE
      - Character count (excluding spaces)
    Constraints:
      - Use .strip(), .title(), .upper(), .replace() or similar.
      - Show counts using len().
    Evaluates tasks: 7, 8, 9
    """
    name = input("Input your full name: ")
    print(f"{name.strip().upper()}")
    print(f"there are {len(name)} character's (including spaces) in your name")



# ---------- Exercise 4 ----------


def ex04():
    """
    Exercise 4 — Comparisons & Conditionals
    Prompt: Ask for a test score (0-100). Print a letter grade using standard bands (A/B/C/D/F)
            Bands: A = 93-100, B = 86-93, C = 78-85, D = 70-77, F = below 70.
    Constraints:
      - Use if/elif/else.
      - Validate that input is within 0-100; if not, print "Invalid".
    Evaluates tasks: 10, 17
    """
    score = int(input("What is your current score (note this must be through 0-100): "))
    if score >= 93:
      print("You got an A great work!")
    elif score >= 86 and score <= 92:
      print("you got a B not bad.")
    elif score >= 78 and score <= 85:
      print("you got a C not the best but passing.")
    elif score >= 70 and score <= 77:
      print("you got a D technically passing but you need to get that grade up.")
    elif score >= 0 and score < 70:
      print("you got a F you are failing get that grade up.")
    else:
      print("Invalid input")



# ---------- Exercise 5 ----------


def ex05():
    """
    Exercise 5 — Logical Operators
    Prompt: Ask if the user has a ticket (y/n) and if they arrived on time (y/n).
            Rules:
              - ticket AND on time  -> "Admitted"
              - ticket AND NOT on time -> "Late check-in"
              - else -> "Denied"
    Constraints:
      - Use and, or, not with booleans derived from y/n.
    Evaluates tasks: 18
    """
    has_ticket = input("Do you have a ticket (Y/N): ").upper()
    if has_ticket in ("Y", "N"):
      on_time = input("Are you on time (Y/N): ").upper()
      if on_time in ("Y", "N"):
        if has_ticket == "Y" and on_time == "Y":
          print("You are allowed in")
        else:
          print("You are not let in")
      else:
        print("invalid input")
    else:
      print("invalid input")



# ---------- Exercise 6 ----------


def ex06():
    """
    Exercise 6 — Input Validation with while
    Prompt: Keep asking for a positive integer until the user enters one. Then print "Thanks! You entered <n>."
    Constraints:
      - Must use a while loop for validation.
    Evaluates tasks: 19
    """
    while True:
      positive = int(input("Input a POSITIVE number: "))
      if positive > 0:
        print("thanks")
        break


# ---------- Exercise 7 ----------


def ex07():
    """
    Exercise 7 — Sentinel Loop & Aggregation
    Prompt: Repeatedly ask for item prices until the user enters 'q'.
            Print the number of items and the average price (2 decimals). If no items were entered, print "No data".
    Constraints:
      - Use a while + sentinel ('q').
      - Track count and sum.
      - 2 decimals can be printed with number:.2f
    Evaluates tasks: 6, 9
    """
    total_price = 0
    while True:
      price = input("What is the price of this item (Press Q to stop): ")
      if price.upper() == "Q":
        print(f"Your total price is ${total_price} without tax.")
        break
      elif price == " ":
        print("No data was given")
      else:
        total_price += float(price)
        continue

# ---------- Exercise 8 ----------


def ex08():
    """
    Exercise 8 — for + range
    Prompt: Ask for a positive integer n (≤ 20). Print the squares of 1..n.
    Constraints:
      - Use for in range(1, n+1).
      - If n is out of bounds (0 <= n <= 20) or not an integer (use try/except for ValueError or TypeError), print "Invalid".
      - Make sure to throw (raise the exception) if n is out of bounds or not a number
      - Print appropriate (different) messages based on the error
    Evaluates tasks: 29, 53
    """
  
    square_num = input("Input a number thats <= to 20: ")
    if not square_num == int():
      try:
          square_num = int(square_num)
      except:
          print("invalid")
    if int(square_num) < 21 :

       
      for n in range(1, square_num+1):
    
        print(n*n)
    

    


# ---------- Exercise 9 ----------


def ex09():
    """
    Exercise 9 — Lists: Build, Index, Membership
    Prompt: Use a loop to have the user enter foods until they type 'q'. Then:
      - Store each food in a list (trim spaces).
      - After 'q', print: first item, last item, list length.
      - Ask for a query food and print whether it's in the list (case-insensitive).
    Constraints:
      - Use .strip(), 'in'.
    Evaluates tasks: 5, 8, 29
    """
    foods = []
    while True:
      print("Press S to serch for a specific object")
      add_food = input("Please put in a food (press Q to quit or V to veiw the list): ").upper()
      if add_food == "V":
        print(foods)
      elif add_food == "Q":
        print(foods)
        print("That is all the food you have chosen")
        break
      elif add_food == "S":
        search = input("What do you want to serch for: ")
        if search in foods:
          print("That item is there")
        else:
          print("That item is not there")
      else:
        foods.append(add_food)  


# ---------- Exercise 10 ----------


def ex10():
    """
    Exercise 10 — Dictionaries: Simple Lookup
    Prompt: Create a dictionary of three state abbreviations to capitals (e.g., {"PA": "Harrisburg", ...}).
            Ask the user for a two-letter abbreviation (case-insensitive) and print the capital or "Unknown".
    Constraints:
      - Use dict literal, key normalization with .upper().
      - Use 'in' or .get().
    Evaluates tasks: 3, 7, 10
    """
  
    pass

# ---------- Exercise 12 ----------


def ex11():
    """
    Exercise 11 — Basic Error Handling (Try/Except)
    Prompt: Ask for two integers and print their quotient. If the user enters bad data or divides by zero,
            print a friendly error and re-prompt once.
    Constraints:
      - Use try/except (catch ValueError and ZeroDivisionError).
      - Only one retry needed.
    Evaluates tasks: 53
    """
    # TODO: Implement per prompt
    pass


def main():
    """Call exercises here. Comment out any you're not ready to run yet."""
    # Uncomment exercises as you complete them:
    # ex01() #done
    # ex02() #done
    # ex03() #done
    # ex04() #done
    # ex05() #done
    # ex06() #done
    # ex07() #done
    # ex08() #cant complete
    # ex09() #done
    ex10()
    # ex11()
    pass


if __name__ == "__main__":
    main()