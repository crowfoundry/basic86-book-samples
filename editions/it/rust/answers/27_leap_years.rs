fn e_bisestile(anno: i32) -> bool {
    (anno % 4 == 0 && anno % 100 != 0)
        || anno % 400 == 0
}

fn main() {
    let mut conta = 0;
    for anno in 1984..=2028 {
        if e_bisestile(anno) {
            print!("{anno} ");
            conta += 1;
        }
    }
    println!();
    println!("{conta} anni bisestili");
}
