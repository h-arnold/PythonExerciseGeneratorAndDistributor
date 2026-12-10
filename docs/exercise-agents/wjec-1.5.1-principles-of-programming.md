# WJEC GCSE Computer Science (2025)

## 1.5.1 Principles of Programming

Good programming practices ensure that software is accessible, reliable, and easy for teams of developers to work on over time. For **Unit 1 (1.5.1)**, learners must understand four core principles: **Readability**, **Extensibility**, **Maintainability**, and **Modularity**.

---

## 1. Readability

**Definition:** Making source code clear, logical, and well-structured so that other programmers (and your future self) can easily read and understand what it does.

### Key Techniques

* **Meaningful naming conventions:** Using self-documenting identifiers for variables, constants, and subroutines.
* **Consistent formatting and indentation:** Properly aligning code blocks (e.g., inside loops and `if` statements) and using whitespace effectively.
* **Comments and documentation:** Adding brief explanations to clarify complex logic.

### Example

```python
# Poor Readability
def c(a, b):
    if a > 50:
        return a - b
    return a

# Good Readability
def apply_discount(total_price, discount_amount):
    """Applies a fixed discount if the total price exceeds £50."""
    minimum_spend = 50
    
    if total_price > minimum_spend:
        return total_price - discount_amount
    
    return total_price
```

---

## 2. Extensibility

**Definition:** Designing code so that new features can be added or existing behaviour modified in the future without having to rewrite large sections of the existing codebase.

### Key Techniques

* **Parameterising code:** Passing values into functions via parameters rather than hardcoding them.
* **Decoupling components:** Keeping different parts of the program independent so changing one doesn't break another.
* **Using design patterns:** Applying proven, reusable structural solutions to common programming problems.

### Example

```python
# Poor Extensibility (Hardcoded tax rate requires editing the function if the rate changes)
def calculate_uk_vat(price):
    return price * 1.20

# Good Extensibility (Parameterised to support any tax rate without altering the function)
def calculate_total_with_tax(price, tax_rate):
    return price * (1 + tax_rate)

# Easily extended to new regions:
uk_total = calculate_total_with_tax(100, 0.20)
de_total = calculate_total_with_tax(100, 0.19)
```

---

## 3. Maintainability

**Definition:** How easily code can be supported, fixed, and updated over its lifespan—such as resolving bugs or adapting to changing user requirements—without accidentally introducing new problems.

### Key Techniques

* **Avoiding code duplication (DRY - Don't Repeat Yourself):** Placing repeated logic in one reusable place so updates only need to happen once.
* **Single Responsibility Principle (SRP):** Ensuring every function or class has one clear, focused job.
* **Version control:** Using tools like Git to track changes, collaborate safely, and revert to working versions if bugs are introduced.

### Example

```python
# Good Maintainability: Single Responsibility + Unit Testing

def is_valid_password(password):
    """Checks if a password is at least 8 characters long."""
    return len(password) >= 8

```

---

## 4. Modularity

**Definition:** Breaking a large, complex program down into smaller, self-contained, independent modules (subroutines/classes) that each perform a specific task. This makes code easier to test, debug, understand, and reuse across projects.

### Key Techniques

* **Using functions and procedures:** Grouping related instructions into callable subroutines.
* **High cohesion and low coupling:** Modules should focus strongly on a single task (high cohesion) while having minimal reliance on the internal workings of other modules (low coupling). **IMPORTANT**: this is not something to be expected of GCSE students but it is worth bearing in mind when designing more complex exercises to steer students in the direction of high cohesion, low coupling solutions naturally.

### Example

```python
# Good Modularity: Breaking an order system into distinct, reusable modules

def validate_stock(item_id, quantity):
    # Checks database for stock availability
    return True

def process_payment(user_id, amount):
    # Handles payment gateway transaction
    return True

def send_confirmation_email(user_email, order_id):
    # Sends receipt to customer
    print(f"Receipt sent to {user_email} for Order #{order_id}")

# Main workflow coordinates the independent modules
def complete_checkout(user_id, user_email, item_id, quantity, total):
    if validate_stock(item_id, quantity):
        if process_payment(user_id, total):
            send_confirmation_email(user_email, 1042)
```

---

## Summary Checklist for Exam Questions

| Principle | Primary Goal | Key Techniques to Mention |
| :--- | :--- | :--- |
| **Readability** | Easy for humans to read and understand | Meaningful identifiers, indentation, comments |
| **Extensibility** | Easy to add new features without rewriting | Parameterisation, open/closed principle, decoupling |
| **Maintainability** | Easy to fix bugs and update safely over time | Avoid duplication, Single Responsibility Principle, unit tests, version control |
| **Modularity** | Break complex systems into independent parts | Functions, procedures, classes, encapsulation, low coupling |
