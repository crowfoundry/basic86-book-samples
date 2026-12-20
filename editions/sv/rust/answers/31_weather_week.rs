fn main() {
    let temperaturer = [3, -1, 5, 8, 6, 11, 2];
    let mut kallast = 0;
    let mut varmast = 0;
    let mut summa = 0;
    for i in 0..temperaturer.len() {
        summa += temperaturer[i];
        if temperaturer[i] < temperaturer[kallast] {
            kallast = i;
        }
        if temperaturer[i] > temperaturer[varmast] {
            varmast = i;
        }
    }
    let medel = summa / 7;
    println!("Kallast: dag {} med {} grader",
        kallast + 1, temperaturer[kallast]);
    println!("Varmast: dag {} med {} grader",
        varmast + 1, temperaturer[varmast]);
    println!("Medel: {medel} grader");
    print!("Varmare än medel:");
    for i in 0..temperaturer.len() {
        if temperaturer[i] > medel {
            print!(" dag {}", i + 1);
        }
    }
    println!();
}
