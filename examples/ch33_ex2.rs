fn biggest(list: &Vec<u32>) -> &u32 {
    let mut best = 0;
    for i in 0..list.len() {
        if list[i] > list[best] {
            best = i;
        }
    }
    &list[best]
}

fn main() {
    let jumps: Vec<u32> = vec![112, 139, 125];
    let record = biggest(&jumps);
    println!("Option's record jump: {record} cm");
}
