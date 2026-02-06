import { useState, useEffect } from 'react';
import { productApi } from '../../services/api';

export default function ProductList() {
  const [products, setProducts] = useState<any[]>([]);
  const [categories, setCategories] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [showCreate, setShowCreate] = useState(false);
  const [newProduct, setNewProduct] = useState({ name: '', base_price: 0, product_type: 'software' });

  const loadProducts = async () => {
    setLoading(true);
    try {
      const res = await productApi.list();
      setProducts(res.data.items || []);
    } catch (err) {
      console.error('加载产品失败', err);
    } finally {
      setLoading(false);
    }
  };

  const loadCategories = async () => {
    try {
      const res = await productApi.getCategories();
      setCategories(res.data.data || []);
    } catch (err) {
      console.error('加载分类失败', err);
    }
  };

  const createProduct = async () => {
    try {
      await productApi.create({ ...newProduct, status: 'active' });
      setShowCreate(false);
      setNewProduct({ name: '', base_price: 0, product_type: 'software' });
      loadProducts();
    } catch (err) {
      alert('创建失败: ' + JSON.stringify(err));
    }
  };

  const toggleStatus = async (id: string, currentStatus: string) => {
    const newStatus = currentStatus === 'active' ? 'inactive' : 'active';
    try {
      await productApi.updateStatus(id, newStatus);
      loadProducts();
    } catch (err) {
      alert('更新状态失败');
    }
  };

  useEffect(() => {
    loadProducts();
    loadCategories();
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
        <h1>产品管理 (WS03)</h1>
        <button onClick={() => setShowCreate(true)} style={{ padding: '8px 16px' }}>
          + 新建产品
        </button>
      </div>

      {categories.length > 0 && (
        <div style={{ marginBottom: 20 }}>
          <strong>产品分类:</strong>
          <div style={{ display: 'flex', gap: 10, marginTop: 10, flexWrap: 'wrap' }}>
            {categories.map((c) => (
              <span key={c.id} style={{ padding: '4px 12px', background: '#e3f2fd', borderRadius: 4, fontSize: 14 }}>
                {c.name}
              </span>
            ))}
          </div>
        </div>
      )}

      {showCreate && (
        <div style={{ padding: 20, background: '#f5f5f5', borderRadius: 8, marginBottom: 20 }}>
          <h3>新建产品</h3>
          <div style={{ display: 'grid', gap: 10, gridTemplateColumns: '2fr 1fr 1fr', marginBottom: 15 }}>
            <input
              placeholder="产品名称"
              value={newProduct.name}
              onChange={(e) => setNewProduct({ ...newProduct, name: e.target.value })}
              style={{ padding: 8 }}
            />
            <input
              type="number"
              placeholder="价格"
              value={newProduct.base_price}
              onChange={(e) => setNewProduct({ ...newProduct, base_price: Number(e.target.value) })}
              style={{ padding: 8 }}
            />
            <select
              value={newProduct.product_type}
              onChange={(e) => setNewProduct({ ...newProduct, product_type: e.target.value })}
              style={{ padding: 8 }}
            >
              <option value="software">软件</option>
              <option value="hardware">硬件</option>
              <option value="service">服务</option>
            </select>
          </div>
          <div style={{ display: 'flex', gap: 10 }}>
            <button onClick={createProduct}>创建</button>
            <button onClick={() => setShowCreate(false)}>取消</button>
          </div>
        </div>
      )}

      {loading ? (
        <p>加载中...</p>
      ) : (
        <table style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead>
            <tr style={{ background: '#f5f5f5' }}>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>名称</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>类型</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>价格</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>状态</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>操作</th>
            </tr>
          </thead>
          <tbody>
            {products.length === 0 && (
              <tr>
                <td colSpan={5} style={{ padding: 20, textAlign: 'center', color: '#999' }}>
                  暂无产品数据，请创建第一个产品
                </td>
              </tr>
            )}
            {products.map((p) => (
              <tr key={p.id}>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>{p.name}</td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>{p.product_type}</td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>¥{p.base_price}</td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>
                  <span style={{
                    padding: '2px 8px',
                    borderRadius: 4,
                    background: p.status === 'active' ? '#4caf50' : '#9e9e9e',
                    color: 'white',
                    fontSize: 12
                  }}>
                    {p.status === 'active' ? '上架' : '下架'}
                  </span>
                </td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>
                  <button onClick={() => toggleStatus(p.id, p.status)}>
                    {p.status === 'active' ? '下架' : '上架'}
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      <div style={{ marginTop: 30, padding: 15, background: '#f5f5f5', borderRadius: 4 }}>
        <strong>功能说明 (WS03):</strong>
        <ul>
          <li>产品目录管理 (软件/硬件/服务)</li>
          <li>多级分类树</li>
          <li>产品上下架控制</li>
          <li>版本管理 (预留)</li>
          <li>定价模型 (一次性/订阅/按量)</li>
        </ul>
      </div>
    </div>
  );
}
