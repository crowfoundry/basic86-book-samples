struct Account {
    owner: String,
    balance: i32,
    history: Vec<i32>,
}

fn apply(account: Account, change: i32) -> Account {
    let mut card = account;
    card.balance += change;
    card.history.push(change);
    card
}

fn main() {
    let mut account = Account {
        owner: String::from("Oskar"),
        balance: 500,
        history: Vec::new(),
    };
    account = apply(account, 200);
    account = apply(account, -150);
    account = apply(account, -80);
    account = apply(account, 200);
    account = apply(account, -320);

    println!("Account of {}, started with 500 c",
        account.owner);
    let mut spent = 0;
    let mut biggest = 0;
    for i in 0..account.history.len() {
        let change = account.history[i];
        if change >= 0 {
            println!("{}. in  {} c", i + 1, change);
        } else {
            println!("{}. out {} c", i + 1, -change);
            spent -= change;
            if -change > biggest {
                biggest = -change;
            }
        }
    }
    println!(
        "Spent: {spent} c, biggest spend: {biggest} c"
    );
    println!("Balance: {} c", account.balance);
}
