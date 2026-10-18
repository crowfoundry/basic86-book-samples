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
    if let Some(i) = find(&lockers, 27) {
        println!("Found 27 at position {i}.");
    } else {
        println!("No 27.");
    }
    let five = find(&lockers, 5).unwrap_or(99);
    println!("Position of 5, or 99: {five}");
}
