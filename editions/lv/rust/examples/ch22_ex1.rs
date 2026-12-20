fn uz_farenheitu(celsijs: i32) -> i32 {
    celsijs * 9 / 5 + 32
}

fn main() {
    println!("0 C ir {} F", uz_farenheitu(0));
    println!("37 C ir {} F", uz_farenheitu(37));
    let varisanas = uz_farenheitu(100);
    println!("100 C ir {varisanas} F");
}
