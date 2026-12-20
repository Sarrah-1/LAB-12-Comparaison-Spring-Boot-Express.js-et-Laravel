package com.example.product;
import java.util.List;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
@RestController @RequestMapping("/api/products")
public class ProductController {
  private final ProductRepository repo;
  public ProductController(ProductRepository repo) { this.repo = repo; }
  @GetMapping public List<Product> all() { return repo.findAll(); }
  @PostMapping @ResponseStatus(HttpStatus.CREATED)
  public Product create(@RequestBody Product p) { p.id = null; return repo.save(p); }
  @PutMapping("/{id}")
  public ResponseEntity<Product> update(@PathVariable Integer id, @RequestBody Product p) {
    if (!repo.existsById(id)) return ResponseEntity.notFound().build();
    p.id = id; return ResponseEntity.ok(repo.save(p));
  }
  @DeleteMapping("/{id}") @ResponseStatus(HttpStatus.NO_CONTENT)
  public void delete(@PathVariable Integer id) { repo.deleteById(id); }
}
