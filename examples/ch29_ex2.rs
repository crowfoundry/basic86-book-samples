fn main() {
    let notice =
        String::from("Club meeting on Friday at six");
    let laura_reads = &notice;
    let oskar_reads = &notice;
    let gus_reads = &notice;
    println!("{laura_reads}");
    println!("{} letters for Oskar",
        oskar_reads.len());
    println!("Gus says: {gus_reads}!");
}
