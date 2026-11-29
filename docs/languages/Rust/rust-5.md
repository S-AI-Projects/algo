---
id: rust-functions
title: Rust Functions
sidebar_position: 3
description: Learn about functions in Rust with examples.
---

# Rust Functions

Functions are reusable blocks of code used to perform a specific task.

Functions help make programs:

- Cleaner
- Reusable
- Easy to understand
- Easy to maintain

In Rust, the `main()` function is the starting point of every program.

## Video Explanation

<LiteYouTubeEmbed
  id="SqT5YglW3qU"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Rust Functions Are Weird (But Be Glad)"
  lazyLoad={true}
  webp
/>

---

# Basic Function Syntax

Functions are created using the `fn` keyword.

## Syntax

```rust
fn function_name() {
    // code
}
```

## Example

```rust
fn greet() {
    println!("Welcome to Rust!");
}

fn main() {
    greet();
}
```

### Output

```text
Welcome to Rust!
```

### Function-level invariant

This function has no parameters or loop. Its postcondition is therefore about its side effect: **after one completed call to `greet()`, standard output contains exactly one additional line, `Welcome to Rust!`, and the function returns the unit value `()`.** It does not change any caller-owned value. `main` invokes it once, so the complete program prints exactly the one line shown above.

Execution trace:

1. Before the call, `main` has printed no greeting.
2. `greet()` runs its `println!` statement, appending `Welcome to Rust!\n` to standard output.
3. The function reaches its closing brace and returns `()`; `main` has made no other output.

The braces delimit the function body, and the empty parentheses mean there are no parameters to pass. Calling `greet()` executes the body; `println!` is the observable side effect. There is no explicit return value.

### Bounded invocation variations

The invariant generalizes to `n` completed calls: standard output contains exactly `n` greeting lines, in order. Each snippet below is a `main` body used with the `greet` definition above. The zero-call case is the boundary: it prints nothing. The other cases test bounded call counts from two through six.

**Boundary: zero calls (expected output: empty).**

```rust
fn main() {}
```

**Two calls (expected output: two greeting lines).**

```rust
fn main() {
    greet();
    greet();
}
```

**Three calls (expected output: three greeting lines).**

```rust
fn main() {
    greet();
    greet();
    greet();
}
```

**Four calls (expected output: four greeting lines).**

```rust
fn main() {
    greet();
    greet();
    greet();
    greet();
}
```

**Five calls (expected output: five greeting lines).**

```rust
fn main() {
    greet();
    greet();
    greet();
    greet();
    greet();
}
```

**Six calls (expected output: six greeting lines).**

```rust
fn main() {
    greet();
    greet();
    greet();
    greet();
    greet();
    greet();
}
```

For example, after the third invocation the intermediate output is three identical lines; no invocation overwrites the earlier output. This is a side-effecting function: it prints but does not return a greeting string.

---

# Function Parameters

Functions can accept values called parameters.

Parameters are written inside parentheses.

## Example

```rust
fn greet(name: &str) {
    println!("Hello, {}", name);
}

fn main() {
    greet("Hemlata");
}
```

### Output

```text
Hello, Hemlata
```

---

# Multiple Parameters

A function can have multiple parameters.

## Example

```rust
fn add(a: i32, b: i32) {
    println!("Sum: {}", a + b);
}

fn main() {
    add(10, 20);
}
```

### Output

```text
Sum: 30
```

---

# Function Return Values

Functions can return values using the return type syntax `->`.

## Example

```rust
fn square(num: i32) -> i32 {
    num * num
}

fn main() {
    let result = square(5);

    println!("Square: {}", result);
}
```

### Output

```text
Square: 25
```

In Rust, the last expression without a semicolon is automatically returned.

---

# Using the `return` Keyword

Rust also allows returning values using the `return` keyword.

## Example

```rust
fn multiply(a: i32, b: i32) -> i32 {
    return a * b;
}

fn main() {
    let result = multiply(4, 5);

    println!("Result: {}", result);
}
```

### Output

```text
Result: 20
```

---

# Functions Without Return Value

Functions that do not return anything have a return type of `()` called the unit type.

## Example

```rust
fn message() {
    println!("This function returns nothing.");
}

fn main() {
    message();
}
```

---

# Function with Boolean Return Type

Functions can also return boolean values.

## Example

```rust
fn is_even(num: i32) -> bool {
    num % 2 == 0
}

fn main() {
    println!("{}", is_even(10));
    println!("{}", is_even(7));
}
```

### Output

```text
true
false
```

---

# Calling Functions Multiple Times

Functions can be reused multiple times in a program.

## Example

```rust
fn greet() {
    println!("Hello from Rust!");
}

fn main() {
    greet();
    greet();
    greet();
}
```

### Output

```text
Hello from Rust!
Hello from Rust!
Hello from Rust!
```

---

# Function Expressions

The last line of a function can act as an expression.

## Example

```rust
fn sum(a: i32, b: i32) -> i32 {
    a + b
}

fn main() {
    let result = sum(3, 7);

    println!("{}", result);
}
```

### Output

```text
10
```

---

# Nested Function Calls

One function can call another function.

## Example

```rust
fn display() {
    println!("Display Function");
}

fn show() {
    display();
    println!("Show Function");
}

fn main() {
    show();
}
```

### Output

```text
Display Function
Show Function
```

---

# Function Ownership Example

Rust follows ownership rules even in functions.

## Example

```rust
fn print_text(text: String) {
    println!("{}", text);
}

fn main() {
    let message = String::from("Rust");

    print_text(message);
}
```

After passing `message`, ownership moves to the function.

---

# Mutable Parameters Example

Functions can work with mutable values.

## Example

```rust
fn main() {
    let mut number = 10;

    increase(&mut number);

    println!("{}", number);
}

fn increase(num: &mut i32) {
    *num += 1;
}
```

### Output

```text
11
```

---

# Advantages of Functions

Functions provide many benefits:

- Code reusability
- Better readability
- Easier debugging
- Organized programs
- Reduced code duplication

---

# Summary

Functions are one of the most important parts of Rust programming.

## Important Points

- Functions are declared using `fn`
- Parameters allow passing values
- Functions can return values
- Rust supports expression-based returns
- Functions improve code organization and reusability

Functions help developers write clean, modular, and efficient Rust programs.