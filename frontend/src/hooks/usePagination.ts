// TRACE: FE-MODERN-001

import { useMemo } from 'react';
import { useSearchParams } from 'react-router-dom';

export function usePagination(defaultPageSize = 10) {
  const [searchParams, setSearchParams] = useSearchParams();

  const page = Number(searchParams.get('page')) || 1;
  const pageSize = Number(searchParams.get('pageSize')) || defaultPageSize;

  const apiParams = useMemo(() => ({
    limit: pageSize,
    offset: (page - 1) * pageSize,
  }), [page, pageSize]);

  const onChange = (nextPage: number, nextPageSize: number) => {
    setSearchParams(prev => {
      const next = new URLSearchParams(prev);
      next.set('page', String(nextPage));
      next.set('pageSize', String(nextPageSize));
      return next;
    });
  };

  return { page, pageSize, apiParams, onChange };
}
