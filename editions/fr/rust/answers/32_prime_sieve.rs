fn main() {
    let mut est_premier = [true; 101];
    est_premier[0] = false;
    est_premier[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if est_premier[n] {
            let mut m = n * n;
            while m <= 100 {
                est_premier[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut nombre = 0;
    for i in 0..est_premier.len() {
        if est_premier[i] {
            print!("{i} ");
            nombre += 1;
        }
    }
    println!();
    println!("{nombre} nombres premiers jusqu'à 100");
}
