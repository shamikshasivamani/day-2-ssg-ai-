**AIXcelerate · AI Training Programme**

# **Study Material**

**Day 4 · Python Collections and Error Handling**

**Day:** Day 4 – Phase 1: Foundations (Python & Data Tools)

**Topics:** Python Collections (List, Tuple, Set, Dictionary), Errors, Exceptions and Exception Handling

**Audience:** First-year B.E./B.Tech students – AIXcelerate 

**Session:** Theory \+ Live Coding · Practical Lab

**Faculty:** Dr. Prabanand S C, Department of AI & Data Science

# **1\. Learning Objectives**

By the end of Day 4, you will be able to:

1. Understand Python collections and why they are used to store multiple values.  
2. Create, access, update and delete elements from lists.  
3. Understand tuples and their immutable nature.  
4. Perform set operations such as union, intersection, difference and symmetric difference.  
5. Create and manipulate dictionaries using keys and values.  
6. Differentiate between lists, tuples, sets and dictionaries.  
7. Understand the difference between errors and exceptions.  
8. Identify common Python errors such as SyntaxError, TypeError, ValueError, NameError and IndexError.  
9. Handle exceptions using try, except, else and finally.  
10. Handle multiple exceptions and raise exceptions manually using the raise keyword.  
11. Write programs that handle unexpected situations without crashing.  
12. Apply collections and exception handling to solve real-world problems.

# **2\. Video Lectures**

The following videos can be used to understand today's concepts. Watch the relevant videos before or after the session for better understanding.

| \# | Video | Channel | What to focus on |
| :---- | :---- | :---- | :---- |
| 1 | Python Lists | Corey Schafer | Creating, accessing and modifying lists |
| 2 | Python Tuples | Corey Schafer | Tuple creation, indexing and immutability |
| 3 | Python Sets | Corey Schafer | Unique elements and set operations |
| 4 | Python Dictionaries | Corey Schafer | Key-value pairs and dictionary methods |
| 5 | Python Errors and Exceptions | Corey Schafer | Errors, exceptions and handling |
| 6 | Python Exception Handling | Programming with Mosh | try, except and finally |

Useful documentation:

* Python Lists: https\://docs.python.org/3/tutorial/datastructures.html  
* Python Built-in Types: https\://docs.python.org/3/library/stdtypes.html  
* Python Errors and Exceptions: https\://docs.python.org/3/tutorial/errors.html

# **3\. Lecture Notes**

## **3.1 Introduction to Python Collections**

### **What are collections?**

A collection is a data structure used to store multiple values in a single variable.

Instead of creating separate variables for every student, we can store all student names in one collection.

**Without collections:**

| student1 \= "Arun" student2 \= "Bala" student3 \= "Divya" student4 \= "Kavi" |
| :---- |

**With collections:**

| students \= \["Arun", "Bala", "Divya", "Kavi"\]   print(students) |
| :---- |

**Output:**

| \['Arun', 'Bala', 'Divya', 'Kavi'\] |
| :---- |

Python provides four important built-in collection types:

| Collection | Ordered | Mutable | Duplicates | Syntax |
| :---- | :---- | :---- | :---- | :---- |
| List | Yes | Yes | Allowed | \[\] |
| Tuple | Yes | No | Allowed | () |
| Set | No guaranteed order | Yes | Not allowed | {} |
| Dictionary | Yes (insertion order) | Yes | Keys must be unique | {key: value} |

**Remember:**

* List → Ordered and changeable.  
* Tuple → Ordered and unchangeable.  
* Set → Unique elements.  
* Dictionary → Key-value pairs.

## **3.2 Lists – Storing Multiple Values**

A list is an ordered and mutable collection that allows duplicate values.

Lists can store different data types.

### **Creating a list**

| students \= \["Arun", "Bala", "Divya", "Kavi"\] marks \= \[85, 90, 78, 95\] mixed \= \["Python", 100, 9.5, True\]   print(students) print(marks) print(mixed) |
| :---- |

**Output:**

| \['Arun', 'Bala', 'Divya', 'Kavi'\] \[85, 90, 78, 95\] \['Python', 100, 9.5, True\] |
| :---- |

### **Accessing list elements**

List indexing starts from 0\.

| movies \= \["Leo", "Jailer", "Vikram", "Master"\]   print(movies\[0\]) print(movies\[2\]) print(movies\[-1\]) print(movies\[-2\]) |
| :---- |

**Output:**

| Leo Vikram Master Vikram |
| :---- |

### **List slicing**

Syntax:

| list\[start:stop:step\] |
| :---- |

The stop index is excluded.

| numbers \= \[10, 20, 30, 40, 50, 60\]   print(numbers\[1:4\]) print(numbers\[:3\]) print(numbers\[2:\]) print(numbers\[::-1\]) |
| :---- |

**Output:**

| \[20, 30, 40\] \[10, 20, 30\] \[30, 40, 50, 60\] \[60, 50, 40, 30, 20, 10\] |
| :---- |

### **Modifying list elements**

Lists are mutable, so we can modify their elements.

| movies \= \["Leo", "Jailer", "Master"\]   movies\[1\] \= "Coolie"   print(movies) |
| :---- |

**Output:**

| \['Leo', 'Coolie', 'Master'\] |
| :---- |

### **Adding elements to a list**

| Method | Purpose | Example |
| :---- | :---- | :---- |
| append() | Adds one element at the end | a.append(10) |
| insert() | Adds an element at a specific position | a.insert(1, 20\) |
| extend() | Adds multiple elements | a.extend(\[30, 40\]) |

**Example:**

| fruits \= \["Apple", "Banana"\]   fruits.append("Mango") print(fruits)   fruits.insert(1, "Orange") print(fruits)   fruits.extend(\["Grapes", "Cherry"\]) print(fruits) |
| :---- |

**Output:**

| \['Apple', 'Banana', 'Mango'\] \['Apple', 'Orange', 'Banana', 'Mango'\] \['Apple', 'Orange', 'Banana', 'Mango', 'Grapes', 'Cherry'\] |
| :---- |

### **Removing elements from a list**

| Method | Purpose |
| :---- | :---- |
| remove(x) | Removes the first matching value |
| pop() | Removes and returns the last element |
| pop(index) | Removes an element at a given index |
| del | Deletes an element or a complete list |
| clear() | Removes all elements |

**Example:**

| players \= \["Dhoni", "Kohli", "Rohit", "Jadeja"\]   players.remove("Rohit") print(players)   players.pop() print(players)   del players\[0\] print(players)   players.clear() print(players) |
| :---- |

**Output:**

| \['Dhoni', 'Kohli', 'Jadeja'\] \['Dhoni', 'Kohli'\] \['Kohli'\] \[\] |
| :---- |

### **Important list methods**

| Method | Description |
| :---- | :---- |
| len() | Returns the number of elements |
| count() | Counts occurrences of an element |
| index() | Returns the index of an element |
| sort() | Sorts the original list |
| reverse() | Reverses the original list |
| copy() | Creates a shallow copy |
| clear() | Removes all elements |

**Example:**

| marks \= \[85, 60, 95, 85, 70\]   print(len(marks)) print(marks.count(85)) print(marks.index(95))   marks.sort() print(marks)   marks.reverse() print(marks) |
| :---- |

**Output:**

| 5 2 2 \[60, 70, 85, 85, 95\] \[95, 85, 85, 70, 60\] |
| :---- |

### **List operations**

| a \= \[10, 20, 30\] b \= \[40, 50\]   print(a \+ b) print(a \* 2\) print(20 in a) print(100 not in a) |
| :---- |

**Output:**

| \[10, 20, 30, 40, 50\] \[10, 20, 30, 10, 20, 30\] True True |
| :---- |

**Real-world example: Student marks management**

| marks \= \[85, 90, 78, 92, 88\]   total \= sum(marks) average \= total / len(marks)   print("Total:", total) print("Average:", average) print("Highest:", max(marks)) print("Lowest:", min(marks)) |
| :---- |

**Output:**

| Total: 433 Average: 86.6 Highest: 92 Lowest: 78 |
| :---- |

## **3.3 Tuples – Fixed Collection of Values**

A tuple is an ordered and immutable collection.

Once created, its elements cannot be changed, added or removed.

### **Creating a tuple**

| student \= ("Darshan", 20, "AI\&DS")   print(student) print(type(student)) |
| :---- |

**Output:**

| ('Darshan', 20, 'AI\&DS') \<class 'tuple'\> |
| :---- |

### **Accessing tuple elements**

| movies \= ("Leo", "Vikram", "Jailer", "Master")   print(movies\[0\]) print(movies\[-1\]) print(movies\[1:3\]) |
| :---- |

**Output:**

| Leo Master ('Vikram', 'Jailer') |
| :---- |

### **Tuple immutability**

| fruits \= ("Apple", "Banana", "Mango")   fruits\[1\] \= "Orange"   print(fruits) |
| :---- |

**Output:**

| TypeError: 'tuple' object does not support item assignment |
| :---- |

Why?

Because tuples are immutable. Their elements cannot be reassigned.

### **Single-element tuple**

A single-element tuple must contain a comma.

| a \= (10) b \= (10,)   print(type(a)) print(type(b)) |
| :---- |

**Output:**

| \<class 'int'\> \<class 'tuple'\> |
| :---- |

### **Tuple methods**

Tuples have only two commonly used methods:

| Method | Description |
| :---- | :---- |
| count() | Counts occurrences |
| index() | Returns the position of an element |

| numbers \= (10, 20, 30, 20, 40\)   print(numbers.count(20)) print(numbers.index(30)) print(len(numbers)) |
| :---- |

**Output:**

| 2 2 5 |
| :---- |

### **Tuple unpacking**

We can assign tuple elements to separate variables.

| student \= ("Arun", 20, "AI\&DS")   name, age, department \= student   print(name) print(age) print(department) |
| :---- |

**Output:**

| Arun 20 AI\&DS |
| :---- |

### **When should we use tuples?**

* When data should not be modified.  
* When storing fixed information.  
* When returning multiple values from a function.  
* When representing coordinates or dates.

**Example:**

| location \= (11.3410, 77.7172)   latitude, longitude \= location   print("Latitude:", latitude) print("Longitude:", longitude) |
| :---- |

**Output:**

| Latitude: 11.341 Longitude: 77.7172 |
| :---- |

## **3.4 Sets – Collection of Unique Elements**

A set is an unordered collection of unique elements.

It automatically removes duplicate values.

### **Creating a set**

| numbers \= {10, 20, 30, 20, 40, 10}   print(numbers) |
| :---- |

**Output:**

| {10, 20, 30, 40} |
| :---- |

Note: The output order of a set is not guaranteed.

### **Creating an empty set**

| a \= {} b \= set()   print(type(a)) print(type(b)) |
| :---- |

**Output:**

| \<class 'dict'\> \<class 'set'\> |
| :---- |

Important: {} creates an empty dictionary, not an empty set.

### **Adding elements**

| languages \= {"Python", "Java"}   languages.add("C")   print(languages) |
| :---- |

The set now contains Python, Java and C. The display order may vary.

### **Adding multiple elements**

| languages \= {"Python", "Java"}   languages.update(\["C", "C++", "JavaScript"\])   print(languages) |
| :---- |

### **Removing elements**

| Method | Description |
| :---- | :---- |
| remove(x) | Removes x; raises KeyError if absent |
| discard(x) | Removes x; does not raise an error if absent |
| pop() | Removes and returns an arbitrary element |
| clear() | Removes all elements |

**Example:**

| numbers \= {10, 20, 30, 40}   numbers.remove(20) print(numbers)   numbers.discard(100) print(numbers)   numbers.clear() print(numbers) |
| :---- |

**Output:**

| {10, 30, 40} {10, 30, 40} set() |
| :---- |

Note: Set output order is not guaranteed.

### **Set operations**

Set operations are useful for comparing two collections.

Consider:

| python\_students \= {"Arun", "Bala", "Divya", "Kavi"} java\_students \= {"Bala", "Divya", "Ravi", "Sana"} |
| :---- |

**1\. Union – \|**

Returns all unique elements from both sets.

| print(python\_students \| java\_students) |
| :---- |

**2\. Intersection – &**

Returns only the common elements.

| print(python\_students & java\_students) |
| :---- |

**3\. Difference – \-**

Returns elements present in the first set but not in the second.

| print(python\_students \- java\_students) |
| :---- |

**4\. Symmetric difference – ^**

Returns elements that are present in either set, but not in both.

| print(python\_students ^ java\_students) |
| :---- |

**Expected results (order may vary):**

| Union: {'Arun', 'Bala', 'Divya', 'Kavi', 'Ravi', 'Sana'}   Intersection: {'Bala', 'Divya'}   Difference: {'Arun', 'Kavi'}   Symmetric Difference: {'Arun', 'Kavi', 'Ravi', 'Sana'} |
| :---- |

### **Set comparison**

| Operation | Symbol | Meaning |  |
| :---- | :---- | :---- | :---- |
| Union | \`A \\ | B\` | All unique elements |
| Intersection | A & B | Common elements |  |
| Difference | A \- B | Elements only in A |  |
| Symmetric Difference | A ^ B | Elements not common to both |  |

### **Real-world example: Event registration**

| day1 \= {"Arun", "Bala", "Divya", "Kavi"} day2 \= {"Bala", "Divya", "Ravi"}   print("All participants:", day1 \| day2) print("Attended both days:", day1 & day2) print("Only Day 1:", day1 \- day2) |
| :---- |

This helps identify unique participants and people who attended multiple events.

## **3.5 Dictionaries – Key-Value Pairs**

A dictionary stores data in key-value pairs.

Each key is unique and is used to access its corresponding value.

### **Creating a dictionary**

| student \= {     "name": "Arun",     "age": 20,     "department": "AI\&DS",     "marks": 90 }   print(student) |
| :---- |

**Output:**

| {'name': 'Arun', 'age': 20, 'department': 'AI\&DS', 'marks': 90} |
| :---- |

### **Accessing dictionary values**

| student \= {     "name": "Arun",     "age": 20,     "marks": 90 }   print(student\["name"\]) print(student\["marks"\]) print(student.get("age")) |
| :---- |

**Output:**

| Arun 90 20 |
| :---- |

### **Difference between \[\] and get()**

| student \= {"name": "Arun", "age": 20}   print(student\["name"\]) print(student.get("department")) |
| :---- |

**Output:**

| Arun None |
| :---- |

If we access a missing key using square brackets, Python raises a KeyError.

| print(student\["department"\]) |
| :---- |

**Output:**

| KeyError: 'department' |
| :---- |

Using get() avoids this error.

We can also provide a default value:

| print(student.get("department", "Not Available")) |
| :---- |

**Output:**

| Not Available |
| :---- |

### **Adding and updating dictionary elements**

| student \= {"name": "Arun", "age": 20}   student\["marks"\] \= 95 student\["age"\] \= 21   print(student) |
| :---- |

**Output:**

| {'name': 'Arun', 'age': 21, 'marks': 95} |
| :---- |

### **Removing dictionary elements**

| Method | Description |
| :---- | :---- |
| pop(key) | Removes the specified key and returns its value |
| popitem() | Removes and returns the last inserted key-value pair |
| del | Deletes a specified key |
| clear() | Removes all elements |

**Example:**

| student \= {     "name": "Arun",     "age": 20,     "marks": 90 }   student.pop("age") print(student)   del student\["marks"\] print(student)   student.clear() print(student) |
| :---- |

**Output:**

| {'name': 'Arun', 'marks': 90} {'name': 'Arun'} {} |
| :---- |

### **Important dictionary methods**

| Method | Description |
| :---- | :---- |
| keys() | Returns all keys |
| values() | Returns all values |
| items() | Returns key-value pairs |
| update() | Updates dictionary values |
| get() | Safely accesses a value |
| copy() | Creates a shallow copy |
| len() | Returns the number of pairs |

**Example:**

| student \= {     "name": "Divya",     "age": 20,     "marks": 95 }   print(student.keys()) print(student.values()) print(student.items()) |
| :---- |

**Output:**

| dict\_keys(\['name', 'age', 'marks'\]) dict\_values(\['Divya', 20, 95\]) dict\_items(\[('name', 'Divya'), ('age', 20), ('marks', 95)\]) |
| :---- |

### **Iterating through a dictionary**

| student \= {     "name": "Divya",     "age": 20,     "marks": 95 }   for key, value in student.items():     print(key, ":", value) |
| :---- |

**Output:**

| name : Divya age : 20 marks : 95 |
| :---- |

### **Nested dictionaries**

A dictionary can contain another dictionary.

| students \= {     "S101": {"name": "Arun", "marks": 85},     "S102": {"name": "Bala", "marks": 92},     "S103": {"name": "Divya", "marks": 95} }   print(students\["S102"\]\["name"\]) print(students\["S103"\]\["marks"\]) |
| :---- |

**Output:**

| Bala 95 |
| :---- |

### **Real-world example: Student database**

| student \= {     "name": "Divya",     "roll\_no": 101,     "department": "AI\&DS",     "marks": \[85, 90, 95\] }   average \= sum(student\["marks"\]) / len(student\["marks"\])   print("Name:", student\["name"\]) print("Roll Number:", student\["roll\_no"\]) print("Average:", average) |
| :---- |

**Output:**

| Name: Divya Roll Number: 101 Average: 90.0 |
| :---- |

## **3.6 Comparing List, Tuple, Set and Dictionary**

| Feature | List | Tuple | Set | Dictionary |
| :---- | :---- | :---- | :---- | :---- |
| Syntax | \[\] | () | {} | {key: value} |
| Ordered | Yes | Yes | No guaranteed order | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Yes | Yes | No | Keys: No |
| Indexing | Yes | Yes | No | Access using keys |
| Main purpose | Store multiple values | Store fixed values | Store unique values | Store related key-value data |

### **When should we use each collection?**

**List:** When you need to store and modify multiple items.

Example: Student marks, shopping cart, movie watchlist.

**Tuple:** When the data should remain unchanged.

Example: Coordinates, fixed configuration, RGB values.

**Set:** When you need unique values or want to compare collections.

Example: Unique email IDs, event participants, common interests.

**Dictionary:** When you want to associate one value with another.

Example: Student details, employee records, product information.

### **Quick collection selection example**

| \# List shopping\_cart \= \["Milk", "Bread", "Eggs"\]   \# Tuple coordinates \= (11.34, 77.71)   \# Set unique\_ids \= {101, 102, 101, 103}   \# Dictionary employee \= {"name": "Arun", "salary": 25000} |
| :---- |

Each collection solves a different problem.

# **3.7 Understanding Errors and Exceptions**

Errors are problems in a program that prevent it from running correctly or producing the expected result.

Not all errors are the same.

### **Types of errors**

There are three commonly discussed categories:

**1\. Syntax Errors**

These occur when Python grammar rules are violated.

Example:

| print("Hello" |
| :---- |

Output:

| SyntaxError: '(' was never closed |
| :---- |

Reason: Closing bracket is missing.

**2\. Runtime Errors**

These occur while the program is executing.

Example:

| a \= 10 b \= 0   print(a / b) |
| :---- |

Output:

| ZeroDivisionError: division by zero |
| :---- |

Reason: A number cannot be divided by zero.

**3\. Logical Errors**

The program runs without crashing, but produces an incorrect result.

Example:

| length \= 10 width \= 5   area \= length \+ width   print("Area:", area) |
| :---- |

Output:

| Area: 15 |
| :---- |

Expected output:

| Area: 50 |
| :---- |

Reason: The programmer used addition instead of multiplication.

### **Error vs Exception vs Exception Handling**

| Term | Meaning | Example |
| :---- | :---- | :---- |
| Error | A problem in the program | Missing bracket |
| Exception | An event raised during execution that interrupts normal program flow | Division by zero |
| Exception Handling | A mechanism to handle exceptions and control what happens next | try-except |

**Simple example:**

| print(10 / 0\) |
| :---- |

The program raises a ZeroDivisionError.

Now handle it:

| try:     print(10 / 0\)   except ZeroDivisionError:     print("Cannot divide by zero") |
| :---- |

Output:

| Cannot divide by zero |
| :---- |

The program handles the exception instead of terminating with an unhandled exception.

## **3.8 Common Python Exceptions**

Python provides several built-in exceptions.

| Exception | Meaning | Example |
| :---- | :---- | :---- |
| SyntaxError | Invalid Python syntax | if x \> 5 without colon |
| IndentationError | Incorrect indentation | Missing indentation inside if |
| NameError | Variable is not defined | print(age) when age is undefined |
| TypeError | Operation on an incompatible type | "Age" \+ 20 |
| ValueError | Correct type but invalid value | int("hello") |
| IndexError | Invalid sequence index | a\[10\] when list has 3 elements |
| KeyError | Dictionary key does not exist | d\["city"\] |
| ZeroDivisionError | Division by zero | 10 / 0 |
| AttributeError | Object does not have the requested attribute or method | 10.upper() |
| FileNotFoundError | Requested file does not exist | Opening a missing file |

### **Example 1 – NameError**

| print(student\_name) |
| :---- |

Output:

| NameError: name 'student\_name' is not defined |
| :---- |

### **Example 2 – TypeError**

| age \= 20 print("Age: " \+ age) |
| :---- |

Output:

| TypeError: can only concatenate str (not "int") to str |
| :---- |

Correction:

| age \= 20 print("Age:", age) |
| :---- |

### **Example 3 – ValueError**

| number \= int("Python") |
| :---- |

Output:

| ValueError: invalid literal for int() with base 10: 'Python' |
| :---- |

### **Example 4 – IndexError**

| movies \= \["Leo", "Jailer", "Vikram"\]   print(movies\[5\]) |
| :---- |

Output:

| IndexError: list index out of range |
| :---- |

### **Example 5 – KeyError**

| student \= {"name": "Arun", "age": 20}   print(student\["marks"\]) |
| :---- |

Output:

| KeyError: 'marks' |
| :---- |

### **Example 6 – ZeroDivisionError**

| a \= 100 b \= 0   print(a / b) |
| :---- |

Output:

| ZeroDivisionError: division by zero |
| :---- |

# **3.9 Exception Handling**

Exception handling is a mechanism used to handle runtime exceptions so that a program can respond gracefully instead of stopping unexpectedly.

Python uses:

* try  
* except  
* else  
* finally  
* raise

### **1\. try block**

The try block contains code that might raise an exception.

### **2\. except block**

The except block handles the exception if one occurs in the try block.

**Example:**

| try:     number \= int(input("Enter a number: "))     print(100 / number)   except:     print("Something went wrong\!") |
| :---- |

**Example Input 1:**

| Enter a number: 10 |
| :---- |

Output:

| 10.0 |
| :---- |

**Example Input 2:**

| Enter a number: 0 |
| :---- |

Output:

| Something went wrong\! |
| :---- |

Note: A bare except catches many exceptions. In real applications, prefer specific exceptions.

### **3\. Handling specific exceptions**

| try:     number \= int(input("Enter a number: "))     result \= 100 / number     print(result)   except ValueError:     print("Please enter a valid number.")   except ZeroDivisionError:     print("Number cannot be zero.") |
| :---- |

**Input 1:**

| Enter a number: abc |
| :---- |

Output:

| Please enter a valid number. |
| :---- |

**Input 2:**

| Enter a number: 0 |
| :---- |

Output:

| Number cannot be zero. |
| :---- |

**Input 3:**

| Enter a number: 20 |
| :---- |

Output:

| 5.0 |
| :---- |

### **4\. Multiple exceptions in one except block**

We can handle multiple exception types using a tuple.

| try:     number \= int(input("Enter a number: "))     print(100 / number)   except (ValueError, ZeroDivisionError):     print("Invalid input or division by zero.") |
| :---- |

This is useful when multiple exceptions require the same response.

### **5\. else block**

The else block executes only when no exception occurs in the try block.

| try:     number \= int(input("Enter a number: "))     result \= 100 / number   except ValueError:     print("Enter numbers only.")   except ZeroDivisionError:     print("Cannot divide by zero.")   else:     print("Result:", result)     print("Operation completed successfully.") |
| :---- |

**Input:**

| Enter a number: 20 |
| :---- |

**Output:**

| Result: 5.0 Operation completed successfully. |
| :---- |

If an exception occurs, the else block will not execute.

### **6\. finally block**

The finally block always executes after the try/except sequence, whether an exception occurs or not, in normal Python control flow.

It is commonly used for cleanup operations.

| try:     number \= int(input("Enter a number: "))     print(100 / number)   except ValueError:     print("Invalid input.")   except ZeroDivisionError:     print("Cannot divide by zero.")   finally:     print("Program execution completed.") |
| :---- |

**Input 1:**

| Enter a number: 20 |
| :---- |

Output:

| 5.0 Program execution completed. |
| :---- |

**Input 2:**

| Enter a number: 0 |
| :---- |

Output:

| Cannot divide by zero. Program execution completed. |
| :---- |

### **When does finally not execute?**

In ordinary Python execution, finally runs even when an exception occurs or a function returns.

However, it may not run if the Python process is forcibly terminated, for example:

* os.\_exit(0) terminates the process immediately without normal cleanup.  
* A forced operating-system termination.  
* A system crash or power failure.

Example:

| import os   try:     print("Inside try")     os.\_exit(0)   except:     print("Inside except")   finally:     print("Inside finally") |
| :---- |

Expected visible output:

| Inside try |
| :---- |

The process terminates immediately, so the except and finally blocks do not execute.

Note: os.\_exit() is not a normal way to exit a Python program. Use sys.exit() when normal Python shutdown and cleanup are needed.

### **7\. raise keyword**

The raise keyword is used to manually raise an exception.

We can use it when a condition is invalid.

**Example: Age validation**

| age \= int(input("Enter your age: "))   if age \< 18:     raise ValueError("Age must be 18 or above.")   print("Eligible to register.") |
| :---- |

**Input 1:**

| Enter your age: 16 |
| :---- |

Output:

| ValueError: Age must be 18 or above. |
| :---- |

**Input 2:**

| Enter your age: 21 |
| :---- |

Output:

| Eligible to register. |
| :---- |

### **Handling a manually raised exception**

| try:     age \= int(input("Enter your age: "))       if age \< 18:         raise ValueError("You must be 18 or above.")   except ValueError as e:     print("Error:", e)   else:     print("Registration successful\!") |
| :---- |

**Input:**

| Enter your age: 16 |
| :---- |

**Output:**

| Error: You must be 18 or above. |
| :---- |

Here, as e stores the exception object so we can display its message.

## **3.10 Complete Exception Handling Flow**

### **Execution flow**

13. Python enters the try block.  
14. If no exception occurs, the else block executes.  
15. If an exception occurs, Python searches for a matching except block.  
16. The matching except block executes.  
17. The finally block executes in either case, during normal exception handling.  
18. Program execution continues if the exception has been handled.

### **Flowchart**

|              START                \|                v           Enter TRY block                \|                v         Exception occurred?            /         \\          NO           YES          \|             \|          v             v       ELSE block    EXCEPT block          \|             \|          \|             \|          \+------\|------+                 \|                 v           FINALLY block                 \|                 v                END |
| :---- |

### **Understanding the complete structure**

| try:     \# Risky code     print("Try block")   except ValueError:     \# Handle the exception     print("Except block")   else:     \# Runs only when there is no exception     print("Else block")   finally:     \# Runs during normal completion     print("Finally block") |
| :---- |

**Case 1 – No exception**

Output:

| Try block Else block Finally block |
| :---- |

**Case 2 – ValueError occurs**

Output:

| Try block Except block Finally block |
| :---- |

## **3.11 Practical Real-World Applications**

### **Example 1 – ATM withdrawal**

| balance \= 5000   try:     amount \= int(input("Enter withdrawal amount: "))       if amount \<= 0:         raise ValueError("Amount must be positive.")       if amount \> balance:         raise ValueError("Insufficient balance.")   except ValueError as e:     print("Transaction failed:", e)   else:     balance \-= amount     print("Withdrawal successful\!")     print("Remaining balance:", balance)   finally:     print("Thank you for using our ATM.") |
| :---- |

**Input:**

| Enter withdrawal amount: 2000 |
| :---- |

**Output:**

| Withdrawal successful\! Remaining balance: 3000 Thank you for using our ATM. |
| :---- |

### **Example 2 – Student marks management using a dictionary**

| students \= {     "Arun": 85,     "Bala": 92,     "Divya": 95 }   try:     name \= input("Enter student name: ")     print("Marks:", students\[name\])   except KeyError:     print("Student not found.")   finally:     print("Search completed.") |
| :---- |

**Input:**

| Enter student name: Divya |
| :---- |

**Output:**

| Marks: 95 Search completed. |
| :---- |

### **Example 3 – Shopping cart using a list**

| cart \= \["Milk", "Bread", "Eggs"\]   try:     item \= input("Enter item to remove: ")     cart.remove(item)   except ValueError:     print("Item is not available in the cart.")   else:     print("Item removed successfully.")   finally:     print("Current cart:", cart) |
| :---- |

**Input:**

| Enter item to remove: Rice |
| :---- |

**Output:**

| Item is not available in the cart. Current cart: \['Milk', 'Bread', 'Eggs'\] |
| :---- |

# **4\. Key Terms**

| Term | Meaning |
| :---- | :---- |
| Collection | A structure used to store multiple values |
| List | Ordered and mutable collection |
| Tuple | Ordered and immutable collection |
| Set | Collection of unique elements |
| Dictionary | Collection of key-value pairs |
| Indexing | Accessing an element using its position |
| Slicing | Extracting a portion of a collection |
| Mutable | Can be modified after creation |
| Immutable | Cannot be modified after creation |
| Union | Combines unique elements from sets |
| Intersection | Returns common elements |
| Difference | Returns elements present in one set but not the other |
| Exception | An event that interrupts normal program execution |
| SyntaxError | Error caused by invalid Python syntax |
| Runtime Error | Error that occurs during program execution |
| Logical Error | Program produces an incorrect result |
| Exception Handling | Mechanism used to handle exceptions |
| try | Contains code that might raise an exception |
| except | Handles an exception |
| else | Executes when no exception occurs |
| finally | Executes during normal completion regardless of an exception |
| raise | Manually raises an exception |
| Traceback | Details the sequence of calls leading to an exception |

