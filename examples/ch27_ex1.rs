struct Member {
    name: String,
    age: u32,
    tasks: u32,
}

fn main() {
    let laura = Member {
        name: String::from("Laura"),
        age: 11,
        tasks: 27,
    };
    println!("{} is {} and has solved {} tasks.",
        laura.name, laura.age, laura.tasks);
}
