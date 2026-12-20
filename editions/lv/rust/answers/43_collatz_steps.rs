fn soli(sakums: u64) -> u64 {
    let mut n = sakums;
    let mut skaits = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        skaits += 1;
    }
    skaits
}

fn main() {
    println!("No 6 līdz 1: {} soļi", soli(6));
    println!("No 27 līdz 1: {} soļi", soli(27));
}
