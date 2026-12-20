<?php
namespace App\Http\Controllers;
use App\Models\Product;
use Illuminate\Http\Request;
class ProductController {
    public function index() { return Product::all(['id', 'name', 'price']); }
    public function store(Request $r) { return response()->json(Product::create($r->only('name', 'price')), 201); }
    public function update(Request $r, int $id) {
        $p = Product::findOrFail($id);
        $p->update($r->only('name', 'price'));
        return $p;
    }
    public function destroy(int $id) { Product::destroy($id); return response()->noContent(); }
}
