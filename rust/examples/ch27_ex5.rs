struct Member {
    name: String,
    age: u32,
    tasks: u32,
}

fn birthday(member: Member) -> Member {
    let mut card = member;
    card.age += 1;
    card
}

fn main() {
    let gus = Member {
        name: String::from("Gus"),
        age: 12,
        tasks: 9,
    };
    let gus = birthday(gus);
    print!("Happy birthday, {}! ", gus.name);
    println!("Now {}, with {} tasks solved.",
        gus.age, gus.tasks);
}
