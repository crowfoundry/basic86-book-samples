fn main() {
    let anslag =
        String::from("Klubben ses fredag klockan sex");
    let laura_laser = &anslag;
    let oskar_laser = &anslag;
    let gus_laser = &anslag;
    println!("{laura_laser}");
    println!("{} byte för Oskar",
        oskar_laser.len());
    println!("Gus säger: {gus_laser}!");
}
