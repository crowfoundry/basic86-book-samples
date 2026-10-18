fn find(list: &Vec<u32>, n: u32) -> Option<usize> {
    for i in 0..list.len() {
        if list[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let lockers: Vec<u32> = vec![14, 9, 27];
    match find(&lockers, 9) {
        Some(i) => println!("Locker 9 is at {i}."),
        None => println!("No locker 9."),
    }
    match find(&lockers, 5) {
        Some(i) => println!("Locker 5 is at {i}."),
        None => println!("No locker 5."),
    }
}
