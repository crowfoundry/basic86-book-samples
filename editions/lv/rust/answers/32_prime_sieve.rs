fn main() {
    let mut ir_pirmskaitlis = [true; 101];
    ir_pirmskaitlis[0] = false;
    ir_pirmskaitlis[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if ir_pirmskaitlis[n] {
            let mut m = n * n;
            while m <= 100 {
                ir_pirmskaitlis[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut skaits = 0;
    for i in 0..ir_pirmskaitlis.len() {
        if ir_pirmskaitlis[i] {
            print!("{i} ");
            skaits += 1;
        }
    }
    println!();
    println!("Pirmskaitļu skaits līdz 100: {skaits}");
}
