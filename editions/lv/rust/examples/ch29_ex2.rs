fn main() {
    let pazinojums =
        String::from("Sapulce piektdien plkst. 18");
    let laura_lasa = &pazinojums;
    let oskars_lasa = &pazinojums;
    let guss_lasa = &pazinojums;
    println!("{laura_lasa}");
    println!("{} baiti Oskaram",
        oskars_lasa.len());
    println!("Guss saka: {guss_lasa}!");
}
