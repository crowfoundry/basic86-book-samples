// TASK: Pocket money account
// POINTS: 25
// BOOK: 27
// GOAL: Apply the five changes with apply(), then print a statement: each
// change as in or out, the total spent, the biggest spend and the
// balance.
// EXPECT:
// Account of Oskar, started with 500 c
// 1. in  200 c
// 2. out 150 c
// 3. out 80 c
// 4. in  200 c
// 5. out 320 c
// Spent: 550 c, biggest spend: 320 c
// Balance: 350 c
// END
struct Account {
    owner: String,
    balance: i32,
    history: Vec<i32>,
}

fn apply(account: Account, change: i32) -> Account {
    let mut card = account;
    card.balance += change;
    // TODO: remember the change in history.
    card
}

fn main() {
    let mut account = Account {
        owner: String::from("Oskar"),
        balance: 500,
        history: Vec::new(),
    };
    account = apply(account, 200);
    // TODO: then -150, -80, 200 and -320, and the statement.
    println!("Account of {}, started with 500 c", account.owner);
    println!("Balance: {} c", account.balance);
}
