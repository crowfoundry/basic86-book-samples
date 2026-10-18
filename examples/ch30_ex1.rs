struct Member {
    name: String,
    age: u32,
}

fn birthday(member: &mut Member) {
    member.age += 1;
}

fn main() {
    let mut gus = Member {
        name: String::from("Gus"),
        age: 12,
    };
    birthday(&mut gus);
    birthday(&mut gus);
    println!("{} is now {}.", gus.name, gus.age);
}
