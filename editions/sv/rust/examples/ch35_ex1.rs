fn behovda_kannor(
    muggar: i32,
    muggar_per_kanna: i32,
) -> i32 {
    // avrunda uppåt: en halvfull kanna ska också göras
    (muggar + muggar_per_kanna - 1) / muggar_per_kanna
}

fn main() {
    let i_fjol = 42;
    let i_ar = (i_fjol * 5 + 3) / 4;
    println!("Väntade muggar: {i_ar}");
    println!("Kannor att göra: {}",
        behovda_kannor(i_ar, 8));
}
