fn walk_report(dog: &str, minutes: i32, puddles: i32) {
    println!(
        "{} walked {} minutes and found {} puddles.",
        dog, minutes, puddles
    );
}

fn main() {
    walk_report("Option", 25, 3);
    walk_report("Option", 40, 7);
}
