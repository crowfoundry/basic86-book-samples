struct Member {
    name: String,
    tasks: u32,
}

fn describe(member: &Member) {
    println!("{} has solved {} tasks.",
        member.name, member.tasks);
}

fn main() {
    let lina = Member {
        name: String::from("Lina"),
        tasks: 31,
    };
    describe(&lina);
    describe(&lina);
    println!("The card is still in the box: {}",
        lina.name);
}
