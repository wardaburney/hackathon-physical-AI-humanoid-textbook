import React from 'react';
import type {Props} from '@theme/Root';
import AIChat from '@site/src/components/AIchat';

export default function Root({children}: Props) {
  return (
    <>
      {children}
      <AIChat />
    </>
  );
}
