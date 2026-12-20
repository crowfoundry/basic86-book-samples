fn main() {
    let temperaturen = [3, -1, 5, 8, 6, 11, 2];
    let mut kaeltester = 0;
    let mut waermster = 0;
    let mut summe = 0;
    for i in 0..temperaturen.len() {
        summe += temperaturen[i];
        if temperaturen[i] < temperaturen[kaeltester] {
            kaeltester = i;
        }
        if temperaturen[i] > temperaturen[waermster] {
            waermster = i;
        }
    }
    let durchschnitt = summe / 7;
    println!("Am kältesten: Tag {} mit {} Grad",
        kaeltester + 1, temperaturen[kaeltester]);
    println!("Am wärmsten: Tag {} mit {} Grad",
        waermster + 1, temperaturen[waermster]);
    println!("Durchschnitt: {durchschnitt} Grad");
    print!("Wärmer als der Durchschnitt:");
    for i in 0..temperaturen.len() {
        if temperaturen[i] > durchschnitt {
            print!(" Tag {}", i + 1);
        }
    }
    println!();
}
