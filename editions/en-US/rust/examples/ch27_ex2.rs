struct Member {
    name: String,
    age: u32,
    tasks: u32,
}

fn main() {
    let mut oskar = Member {
        name: String::from("Oskar"),
        age: 12,
        tasks: 25,
    };
    oskar.tasks += 3;
    oskar.name.push_str(" Rustwell");
    println!("{}: {} tasks", oskar.name, oskar.tasks);
}
