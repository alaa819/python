# WEEK 2 - TUTORIAL 2

## 1. Identify the Components

### 1.1 Inputs
- Age
- Accompanied by an adult (Yes/No)
- Valid ticket (Yes/No)

### 1.2 Process
Check if:
(Age >= 13 OR Accompanied by Adult) AND Valid Ticket

### 1.3 Output
- Entry Allowed
- Entry Denied

---

## 2. Design the Algorithm

### 2.2 Truth Table

| Age >= 13 | Adult | Ticket | Allowed |
|------------|--------|---------|----------|
| F | F | F | F |
| F | F | T | F |
| F | T | F | F |
| F | T | T | T |
| T | F | F | F |
| T | F | T | T |
| T | T | F | F |
| T | T | T | T |

### 2.3 Algorithm

1. Start
2. Input age
3. Input accompanied by adult
4. Input valid ticket
5. Check if (age >= 13 OR accompanied by adult) AND valid ticket
6. If true, display "Entry Allowed"
7. Otherwise display "Entry Denied"
8. End

### 2.4 Pseudocode

BEGIN

INPUT age

INPUT adult

INPUT ticket

IF ((age >= 13 OR adult = TRUE) AND ticket = TRUE) THEN

    DISPLAY "Entry Allowed"

ELSE

    DISPLAY "Entry Denied"

END IF

END

---

## 3. Evaluate Expression

### Test Case 1

Age = 10

Adult = Yes

Ticket = Yes

Result = Entry Allowed

### Test Case 2

Age = 10

Adult = No

Ticket = Yes

Result = Entry Denied

### Test Case 3

Age = 15

Adult = No

Ticket = Yes

Result = Entry Allowed