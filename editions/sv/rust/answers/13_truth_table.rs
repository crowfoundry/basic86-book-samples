fn main() {
    let t = true;
    let f = false;
    println!("a     b     och   eller");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    println!("{t}  {f} {}  {}", t && f, t || f);
    println!("{f} {t}  {}  {}", f && t, f || t);
    println!("{f} {f} {}  {}", f && f, f || f);
}
