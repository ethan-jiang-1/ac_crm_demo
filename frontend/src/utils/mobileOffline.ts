// GOAL/TRACE: GOAL-MOBILE-001 | VS-MOBILE-001 | US-MOBILE-001 | SC-MOBILE-001

export type OfflineRecord = {
  id: string;
  customer_id: string;
  customer_name?: string;
  customer_updated_at?: string | null;
  follow_up_type: string;
  content: string;
  created_at: string;
};

const DB_NAME = 'crm_mobile_offline';
const DB_VERSION = 1;
const STORE_RECORDS = 'records';
const STORE_CUSTOMERS = 'customers';

const openDB = () =>
  new Promise<IDBDatabase>((resolve, reject) => {
    if (!('indexedDB' in window)) {
      reject(new Error('indexedDB not supported'));
      return;
    }
    const request = indexedDB.open(DB_NAME, DB_VERSION);
    request.onupgradeneeded = () => {
      const db = request.result;
      if (!db.objectStoreNames.contains(STORE_RECORDS)) {
        db.createObjectStore(STORE_RECORDS, { keyPath: 'id' });
      }
      if (!db.objectStoreNames.contains(STORE_CUSTOMERS)) {
        db.createObjectStore(STORE_CUSTOMERS, { keyPath: 'id' });
      }
    };
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });

const withStore = async <T>(
  storeName: string,
  mode: IDBTransactionMode,
  callback: (store: IDBObjectStore) => IDBRequest<T>
) => {
  const db = await openDB();
  return new Promise<T>((resolve, reject) => {
    const tx = db.transaction(storeName, mode);
    const store = tx.objectStore(storeName);
    const request = callback(store);
    request.onsuccess = () => resolve(request.result as T);
    request.onerror = () => reject(request.error);
  });
};

export const saveOfflineRecord = (record: OfflineRecord) =>
  withStore(STORE_RECORDS, 'readwrite', (store) => store.put(record));

export const getOfflineRecords = () =>
  withStore<OfflineRecord[]>(STORE_RECORDS, 'readonly', (store) => store.getAll());

export const removeOfflineRecord = (recordId: string) =>
  withStore(STORE_RECORDS, 'readwrite', (store) => store.delete(recordId));

export const saveCustomerCache = <T extends { id: string }>(customers: T[]) =>
  withStore(STORE_CUSTOMERS, 'readwrite', (store) => {
    customers.forEach((customer) => store.put({ ...customer, id: customer.id }));
    return store.getAll();
  });

export const getCustomerCache = <T extends { id: string }>() =>
  withStore<T[]>(STORE_CUSTOMERS, 'readonly', (store) => store.getAll());
