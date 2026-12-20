fn kekse_dazu(napf: &mut u32, wie_viele: u32) {
    *napf += wie_viele;
}

fn main() {
    let mut napf: u32 = 3;
    kekse_dazu(&mut napf, 2);
    kekse_dazu(&mut napf, 4);
    println!("Kekse im Napf: {napf}");
}
