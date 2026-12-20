// Izvada pulciņa zvaigžņu karogu.
// platums ir zvaigznīšu skaits joslā.
fn josla(platums: i32) {
    for _ in 0..platums {
        print!("*");
    }
    println!(); /* beidzam rindu */
}

fn main() {
    josla(9); // 9 ietilpst pulciņa logā
    // izslēgts: ZM-801 ekrānam par platu
    // josla(80);
}
